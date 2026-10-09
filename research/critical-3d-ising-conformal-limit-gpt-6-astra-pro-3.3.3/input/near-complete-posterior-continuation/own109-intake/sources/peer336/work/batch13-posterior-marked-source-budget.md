# B13: a marked-source budget for the complete Gaussian allocation posterior

Unit: Ising 3.3.6. Author: posterior contributor. Date: 2026-10-09 UTC. Development manuscript; complete independent nonparticipant review is required. Every earlier mathematical manuscript remains unchanged.

The complete even posterior admits an all-degree upper bound with the exact source coefficient A and an explicit spin-covariance operator and determinant cost. The source variance and actual output denominator are retained. The theorem applies directly to the coordinate Gaussian allocation channel of GA, and also strengthens the even coefficient in the already studied physical quotient. Its additional spectral cost is built from the spin kernel G; the original GA operator built from G squared does not by itself pay that cost.

The nonstationary norm bridge is credited to peer Ising 3.3.3 QNB. Its proof is checked below for the different single Gaussian allocation channel. DL supplies the actual first-root source inequalities. QAB supplies the useful all-subset factorial organization, but its even bound discards a correlation and leaves T squared. The new marked Gaussian generating function retains the exact A while summing every degree. The GP finite-degree source path and the NCS/QNC determinant method are credited separately; their matrices and source factors are not identified with this theorem.

## 1. Original source, two permitted channels and theorem

Let the original law be a finite free zero-field ferromagnetic pair-Ising model with finite nonnegative couplings. Physical labels may repeat among observation copies. Keep a nonnegative nonzero source and its original variance:

\[
X=\sum_xw_x\sigma_x,\qquad C=EX^2>0,\qquad
F_x=E(X\sigma_x),\qquad s_x=F_x^2/C.
\tag{PS1}
\]

For two independent original replicas let \(q=\sigma\tau\), \(m=E(X^2/C\mid q)\), and \(d=E(XX'/C\mid q)\). Thus \(Em=1\), \(Ed=0\). No changed-graph or posterior variance replaces C. Take a finite set I of observation copies, with physical site \(x_i\), and independent observation noise at every copy. Either of the following channels is allowed:

* **Direct Gaussian allocation:** \(Y_i=\sqrt{r_i}\,q_{x_i}+N_i\). Its reference is the product of the balanced one-bit Gaussian mixtures \(\mu_r(dy)=\prod_i\phi(y_i)e^{-r_i/2}\cosh(\sqrt{r_i}y_i)dy_i\), and \(T_i=\tanh(\sqrt{r_i}y_i)\).
* **Physical quotient:** the two original spin observations \(Y_i=\sqrt{r_i}\sigma_{x_i}+N_i\), \(Y_i'=\sqrt{r_i}\tau_{x_i}+N_i'\), with output \((|Y_i|,|Y_i'|,\operatorname{sgn}Y_i\operatorname{sgn}Y_i')\). The reference is the product of the two balanced one-bit mixtures at each copy, and \(T_i=\tanh(\sqrt{r_i}y_i)\tanh(\sqrt{r_i}y_i')\), as in QNB.

The copies are conditionally independent given the complete original q, even when physical sites repeat. For the second channel, this is the QNB/PAI quotient kernel, not a claim about the unquotiented two-spin record. In both cases the density of the local conditional kernel relative to its reference is exactly \(1+q_{x_i}T_i\). Consequently, for a centered real target h(q),

\[
D_r=E_q\prod_i(1+q_{x_i}T_i),\qquad
N_{r,h}=E_q\!\left[h\prod_i(1+q_{x_i}T_i)\right],\qquad
\mathcal J_r(h)=\int\frac{N_{r,h}^2}{D_r}\,d\mu_r.
\tag{PS2}
\]

The last integral is the complete actual posterior square. The reference product law does not assert independence of the physical q coordinates.

Choose strong precisions \(0\le r_i^+\le r_0<1\) and weak precisions

\[
0\le r_i^-\le 6^{-1/(1-r_0)}r_i^+.
\tag{PS3}
\]

At the strong end write \(e_i=E_{\mu_{r^+}}T_i^2\), and define, using the copied spin covariance \(G_{ij}=E\sigma_{x_i}\sigma_{x_j}\),

\[
K=D_{\sqrt e}G D_{\sqrt e},\qquad
\kappa=\|K\|_{\rm op},\qquad J=\operatorname{Tr}K^2,
\qquad A_e=\sum_i e_i s_{x_i}^2.
\tag{PS4}
\]

The matrix K is positive semidefinite and entrywise nonnegative. Suppose \(\kappa<1\), and put \(h_0=1-\kappa^2\). Define the explicit nonnegative factor

\[
\mathscr P(\kappa,J)
=2+\frac{10\kappa^2+5J}{h_0}
+\frac{8\kappa^4+6\kappa^2J+J^2}{h_0^2}.
\tag{PS5}
\]

**Complete-posterior theorem.** For either channel,

\[
\boxed{
\begin{aligned}
\int D_{r^-}^{-2}\,d\mu_{r^-}
&\le \exp(J/h_0),\\
\operatorname{Var}E(m\mid\text{weak output})
&\le
A_e\frac{\kappa}{h_0}\,
\mathscr P(\kappa,J)\exp(J/h_0).
\end{aligned}}
\tag{PS6}
\]

There is no requirement \(J<1\). An upper bound uniform in a varying family does require paying the displayed cost. The source quantity is exactly \(A_e\), including a remote or tiny observation window, without replacing it by \((\sum e_i s_{x_i})^2\) or \(s_*\sum e_i s_{x_i}\). The estimate gives no general bound using only the overlap matrix \(D_{\sqrt e}G^{\circ2}D_{\sqrt e}\).

## 2. Checking the real-denominator bridge for direct Gaussian allocation

The physical-quotient case of this section is exactly the independently reviewed QNB13–16 theorem. For the direct Gaussian channel, conditioning on q gives a Gaussian vector with means \(\sqrt{r_i}q_{x_i}\) and unit noise. Multiplying its conditional density by the original q prior gives the positive density \(p_r=\mu_rD_r\); inserting h gives the signed density \(a_r=\mu_rN_{r,h}\). These formulas prove PS2 directly by Bayes' rule. For the physical quotient the local simultaneous-sign orbit computation is QNB2–4; its independent orientations represent that quotient only.

Start from \(r^+\) and apply coordinatewise standard Ornstein–Uhlenbeck transitions \(y\mapsto e^{-v}y+\sqrt{1-e^{-2v}}z\). The reference, actual output and signed output all evolve by the same Fokker–Planck equation, and their new precisions are \(r_i(v)=e^{-2v}r_i^+\). For the physical quotient use this transition on both raw coordinates at each copy; its equivariance under simultaneous reversal makes it a legitimate quotient degradation. For direct Gaussian allocation no quotient or auxiliary orientation is needed.

For either product reference the potential is a sum of one-coordinate terms \(y^2/2-\log\cosh(\sqrt{r_i(v)}y)\). Its Hessian is bounded below by \(cI\), where \(c=1-r_0>0\). The standard curvature/entropy argument, reconstructed in QNB8 and its full review, gives

\[
\operatorname{Ent}_{\mu_v}(g^2)
\le\frac2c\int|\nabla g|^2\,d\mu_v.
\tag{PS7}
\]

The number of raw coordinates has no role in this constant. This is the same analytic input and proof as QNB; no ordinary Ising covariance theorem is being transferred to an allocation posterior.

Here is the needed nonstationary calculation, including its changing reference. If the reference \(\mu_v\) and a positive density \(a_v\) both solve the common forward equation and \(f_v=a_v/\mu_v\), differentiation and integration by parts give

\[
\frac d{dv}\int f_v^p\,d\mu_v
=-p(p-1)\int f_v^{p-2}|\nabla f_v|^2\,d\mu_v.
\tag{PS8}
\]

For a varying exponent \(p(v)\), its logarithmic norm derivative equals

\[
\frac{p'}{p^2}
\frac{\operatorname{Ent}_{\mu_v}(f_v^p)}{E_{\mu_v}f_v^p}
-(p-1)\frac{E_{\mu_v}f_v^{p-2}|\nabla f_v|^2}
{E_{\mu_v}f_v^p}.
\tag{PS9}
\]

PS7 with \(g=f_v^{p/2}\) and \(p'=2c(p-1)\) makes this derivative nonpositive for \(p>1\), and nonnegative for \(p<1\), \(p\ne0\). The latter direction uses \(p'<0\). Every finite D has \(D\le2^{|I|}\) and
\(D\ge\prod_i(1-|T_i|)\ge\exp(-2\sum_i\sqrt{r_i^+}|y_i|)\), with one selected raw coordinate per copy in the quotient case. Gaussian mixture tails therefore justify all finite positive and negative moments and integration by parts. They also give continuity at p=0 with geometric norm \(\exp E\log D\). Thus the reverse curve passes through zero without division there.

At \(v_*=\log6/(2c)\), the curve starting at p=1/2 ends at p=-2, and the curve starting at p=2 ends at p=7. For the signed N, start a positive majorant \(\sqrt{N^2+\varepsilon^2}\), propagate it with the same reference kernel, use conditional Jensen to majorize the propagated absolute N, and then send \(\varepsilon\downarrow0\). This is QNB's signed-target argument in the presently verified flow. If

\[
\mathcal B=E_{\mu_{r^+}}D_{r^+}^2,\qquad
\mathcal S=E_{\mu_{r^+}}N_{r^+,m-1}^2,
\]

the resulting inequalities are

\[
\boxed{
E_{\mu_{r^-}}D_{r^-}^{-2}\le\mathcal B^2,\qquad
\mathcal J_{r^-}(m-1)\le\mathcal S\mathcal B.}
\tag{PS10}
\]

Indeed \(ED_{r^+}=1\) and Hölder imply \((E\sqrt{D_{r^+}})^2\ge\mathcal B^{-1}\); reverse norm monotonicity gives the inverse square bound. Forward monotonicity gives \(\|N_{r^-}\|_4\le\|N_{r^+}\|_2\). Applying Hölder to the actual integral \(N^2/D\) gives the second inequality. Additional coordinatewise OU degradation covers the whole range PS3 and zero weak precisions, by reference Jensen for the inverse moment and actual conditional-expectation contraction for the posterior energy.

In the direct channel \(e_i=b(r_i^+)\); in the quotient it is \(e_i=b(r_i^+)^2\), where b is the posterior square of an unbiased scalar Gaussian bit. In particular

\[
0\le b(r)\le\min(r,1).
\tag{PS11}
\]

For completeness, in the scalar continuous observation \(O_t=tq+B_t\), the posterior mean \(z_t=\tanh O_t\) satisfies \(dz_t=(1-z_t^2)dW_t\) in the innovation Brownian motion. Thus \((Ez_t^2)'=E(1-z_t^2)^2\le1\), with value zero at t=0. This proves the r bound, and boundedness proves the other bound. No conditional reliability is replaced pointwise by this average.

## 3. Exact source coefficients and the marked all-degree comparison

The independent symmetric reference variables \(T_i\) give orthogonal products indexed by copied subsets. By the original two-replica identities in DL10,

\[
\mathcal B=\sum_{S\subset I}e_SG_S^4,\qquad
\mathcal S=\sum_{S\subset I}e_S
\frac{G_S^2\operatorname{Cov}(X^2,\sigma_S)^2}{C^2}.
\tag{PS12}
\]

Here \(\sigma_S\) is the product at the physical sites of the copied subset and \(G_S=E\sigma_S\). Formal copies are kept distinct in the subset sum; physical coincidences are reduced only inside moments. Empty centered source coefficients and all odd-size even-source coefficients vanish.

The accepted DL7–8 inequalities hold for every even formal list, including repetitions:

\[
0\le G_S\le\operatorname{Wick}_G(S),\qquad
0\le\frac{\operatorname{Cov}(X^2,\sigma_S)}{C}
\le2\sum_{a<b}\sqrt{s_{i_a}s_{i_b}}G_{S\setminus\{a,b\}}.
\tag{PS13}
\]

They follow from the first-root current recursion and its centered two-source insertion; their complete proofs and independent review are retained. No new general Ursell sign is assumed. Every spin correlation in PS13 lies in [0,1].

For an even length \(n\ge2\) put \(L=n(n-1)/2\). Cauchy–Schwarz only over these L marked pairs, followed by \(G_S^2G_{S\setminus\{a,b\}}^2\le G_SG_{S\setminus\{a,b\}}\), gives

\[
\frac{G_S^2\operatorname{Cov}(X^2,\sigma_S)^2}{C^2}
\le4L\sum_{a<b}s_{i_a}s_{i_b}
\operatorname{Wick}_G(S)
\operatorname{Wick}_G(S\setminus\{a,b\}).
\tag{PS14}
\]

The two Wick sums are kept intact. Squaring their pairing expansions again would create the unsummable extra factorial which this argument avoids. Keeping the actual squared correlations instead is useful at fixed degree, as in GP, but does not itself provide the present all-degree sum.

Let \(\phi,\psi\) be independent centered Gaussian vectors with covariance equal to the copied spin covariance G. Define

\[
Z=\sum_i e_i\phi_i\psi_i,\qquad
L_s=\sum_i e_i s_{x_i}\phi_i,\qquad
\mathcal D(z)=E[L_s^2e^{zZ}],\qquad
\mathcal Z(z)=Ee^{zZ}.
\tag{PS15}
\]

For each marked pair, the unrestricted ordered label sum in PS14 is exactly \(E[L_s^2Z^{n-2}]\). The original subset sum is the distinct ordered sum divided by n!, and extending to unrestricted labels increases it. There are L choices of the pair. Therefore

\[
\mathcal S
\le\sum_{\substack{n\ge2\\n\ {m even}}}
\frac{n(n-1)}{(n-2)!}E[L_s^2Z^{n-2}]
=\mathcal D''(1)+4\mathcal D'(1)+2\mathcal D(1).
\tag{PS16}
\]

The factor is \(4L^2/n!=n(n-1)/(n-2)!\). All moments in this sum are nonnegative because G is entrywise nonnegative and the two Gaussian Wick sums are nonnegative. There is no independent physical Gaussian replacement in the statement.

Likewise, \(G_S^4\le G_S^2\le\operatorname{Wick}_G(S)^2\), and the same subset-to-ordered extension gives

\[
\mathcal B\le\mathcal Z(1).
\tag{PS17}
\]

Both comparisons are summed only in the integrability domain established next. This retains every degree of the finite density and does not take an unbounded-degree supremum of a fixed-degree Gram bound.

## 4. The marked determinant and its derivative payment

Set \(a_i=\sqrt{e_i}s_{x_i}\), so \(\|a\|_2^2=A_e\). The vectors \(D_{\sqrt e}\phi\) and \(D_{\sqrt e}\psi\) are independent Gaussian vectors with covariance K; thus Z is their Euclidean inner product and \(L_s\) is the first vector paired with a. Gaussian integration, valid also for singular G or K by their positive square roots, gives

\[
\mathcal Z(z)=\det(I-z^2K^2)^{-1/2},\qquad
\mathcal D(z)=\mathcal Z(z)P(z),\qquad
P(z)=a^TK(I-z^2K^2)^{-1}a.
\tag{PS18}
\]

The formula follows by conditioning on the first Gaussian vector and integrating its resulting quadratic exponential; equivalently invert the two-block Gaussian precision. If \(|z|\kappa<1\), its precision is strictly positive on the covariance support. The same holds in a neighborhood of z=1. Polynomial insertions and their derivatives are absolutely integrable there. For example \(|Z|\le(\|D_{\sqrt e}\phi\|^2+\|D_{\sqrt e}\psi\|^2)/2\), whose quadratic exponential is integrable for this strict inequality. This justifies every sum and derivative in PS16–18.

Write \(\ell(z)=\log\mathcal Z(z)\). At z=1, spectral calculus gives

\[
\begin{aligned}
P&\le A_e\kappa/h_0,&
P'&\le 2A_e\kappa^3/h_0^2,&
P''&\le2A_e\kappa^3/h_0^2+8A_e\kappa^5/h_0^3,\\
\ell'&\le J/h_0,&
\ell''&\le J/h_0+2\kappa^2J/h_0^2,&
\mathcal Z(1)^2&\le e^{J/h_0}.
\end{aligned}
\tag{PS19}
\]

For the last estimate use \(-\log(1-x)\le x/h_0\) for \(0\le x\le\kappa^2\), then sum over eigenvalues. The other derivatives follow from the resolvent: \(P'=2z\,a^TK^3(I-z^2K^2)^{-2}a\), and \(P''=2a^TK^3(I-z^2K^2)^{-2}a+8z^2a^TK^5(I-z^2K^2)^{-3}a\). Also \(\ell'=z\operatorname{Tr}[K^2(I-z^2K^2)^{-1}]\). The matrices in these formulas commute because they are functions of the same K.

Expanding PS16 through \(\mathcal D=\mathcal ZP\) gives

\[
\mathcal S\le\mathcal Z(1)
\{P''+(2\ell'+4)P'+[\ell''+(\ell')^2+4\ell'+2]P\}
\le\mathcal Z(1)A_e\frac{\kappa}{h_0}\mathscr P(\kappa,J).
\tag{PS20}
\]

Indeed the terms after extracting \(A_e\kappa/h_0\) are exactly 2, \((10\kappa^2+5J)/h_0\), and \((8\kappa^4+6\kappa^2J+J^2)/h_0^2\). No division by \(A_e\) or \(\kappa\) is required: at zero K the original observations contain no source information and all source bounds are zero. Combining PS10, PS17 and PS19–20 proves PS6.

## 5. The original GA profile, with its explicit additional cost

Return to the direct Gaussian allocation observation of GA:

\[
Y_i(t)=\sqrt t\,u_iq_{x_i}+N_i,\qquad
M=D_uG^{\circ2}D_u,\qquad
A=\sum_i u_i^2s_{x_i}^2,
\]

and now define two additional spin-covariance costs

\[
K_0=D_uGD_u,\qquad \rho=\|K_0\|_{\rm op},\qquad
\Xi=\operatorname{Tr}K_0^2
=\sum_{i,j}u_i^2u_j^2G_{ij}^2.
\tag{PS21}
\]

Take \(r_i^-=tu_i^2\), \(r_i^+=36tu_i^2\), \(r_0=1/2\). Whenever \(36t\max_i u_i^2\le1/2\), PS3 holds. PS11 gives \(e_i\le36tu_i^2\). Diagonal congruence bounds the norm, and nonnegative entrywise summation bounds the Hilbert–Schmidt cost, yielding

\[
A_e\le36tA,\qquad \kappa\le36t\rho,
\qquad J\le(36t)^2\Xi.
\tag{PS22}
\]

No Loewner inequality between K and \(36tK_0\) is used. Put \(x=(36t\rho)^2\), \(y=(36t)^2\Xi\). If also \(x<1\), monotonicity of the explicit right side in its nonnegative scalar costs proves

\[
\boxed{
V_m(t)\le
1296t^2A\frac{\rho}{1-x}e^{y/(1-x)}
\left\{2+\frac{10x+5y}{1-x}
+\frac{8x^2+6xy+y^2}{(1-x)^2}\right\}.}
\tag{PS23}
\]

This is the whole actual posterior variance for every stated positive time. It is not a time-zero derivative or a posterior sampled under an independent field. For families with \(\rho\le\bar\rho\) and \(\Xi\le\bar\Xi<\infty\), it gives \(V_m(t)\le Kt^2A\) on one fixed positive interval; the interval and K depend only on those two bounds and a uniform bound on \(\max u_i^2\). Under the usual \(\|M\|\le1\), the latter is already at most one. Also \(\rho\le\sqrt\Xi\), so a bounded \(\Xi\) suffices together with that convention.

This condition allows \(\sum_i u_i^2\) to grow. For instance, on N independent identical nondegenerate ferromagnetic edges, assign \(u_i=N^{-1/4}\) to every one of the 2N vertices. If the edge correlation is fixed \(g\in(0,1)\), then \(\rho=(1+g)N^{-1/2}\), \(\Xi=2(1+g^2)\), while \(\sum_i u_i^2=2\sqrt N\). This exact block-matrix calculation only separates the stated hypotheses; it is not a critical-lattice example or a numerical test. A source on both endpoints of an edge has a nonconstant even allocation source, so the class does not require m to be constant.

There is a general finite consequence without assuming \(\|M\|\le1\). If \(\Xi>0\), set \(L=\sqrt\Xi\) and \(t=(20000L)^{-1}\). Positivity gives \(\max u_i^2\le\rho\le L\), and the entrywise inequality \(G_{ij}^2\le G_{ij}\) gives \(\|M\|\le\rho\) by the absolute-vector quadratic form. The two PS23 parameters obey \(x,y\le(36/20000)^2<1/1000\). Hence the coefficient multiplying \(t^2A\rho\) in PS23 is less than 3000, as follows directly by replacing x and y with 1/1000 in its increasing scalar expression. Thus \(V_m(t)\le(3/20)tA\). The exact GA odd projection and posterior FKG give

\[
\delta\ge\delta_t
\ge\frac{tA}{1+t\|M\|}-V_m(t)
\ge\frac12tA,
\qquad
\boxed{\delta\ge\frac{A}{40000\sqrt\Xi}.}
\tag{PS24}
\]

The numerical slack uses \(t\|M\|\le1/20000\). If \(\Xi=0\), every u is zero and no ratio is asserted; the observation is independent noise. PS24 is a weaker, cost-dependent general physical comparison. It does not assert \(\delta\ge cA\) under only \(\|M\|\le1\), nor the desired universal optimized obstacle comparison. The theorem estimates \(V_m\) itself; it does not separately upper-bound \(E\|H_t^m\|_{\rm HS}^2\), which need not follow by differentiating an upper bound.

## 6. Critical completion, countable observation and provenance

At a fixed finite source and copied observation window, the coefficient statements are finite original spin moments and pass through the prescribed free-box limit. In the direct Gaussian channel PS2 is a finite mixture with the common exponential lower bound used in Section 2. Original source moments, fixed variances and finite mixture integrals therefore pass by the same bounded-source Gaussian-tail domination. Restoring a fixed nonnegative summable source gives uniform convergence of X and X squared, with a positive eventual original variance; keep the final observation precisions fixed. Alternatively the finite-window theorem can be proved directly from the actual infinite free-state moments and the already completed original allocation source interface. No assertion about a quenched infinite allocation disintegration under local convergence is required.

For countably many independent observation copies, suppose all finite strong restrictions have \(\kappa\le\bar\kappa<1\), \(J\le\bar J<\infty\), and \(A_e\le\bar A_e<\infty\). PS17 and PS20 uniformly bound the exact positive density and source sums in PS12. Their finite-reference density martingales are L2 bounded and converge in L1 to the genuine full densities, preserving their masses and cylinder laws. The corresponding weak reference densities are also L2 bounded by reference-kernel Jensen. Fatou gives the complete inverse-square bound and strict positivity almost everywhere. Actual posterior conditional expectations converge in L2 by martingale projection. Thus PS6 passes with the barred costs. No infinite whitening or square-summable vector of Gaussian noise is postulated. For a direct GA profile with finite \(\Xi\) and A, PS22 supplies the needed restrictions at every permitted t, so PS23–24 pass as well.

These are fixed-source, fixed-real-scale statements before varying a Gaussian source radius or geometry. They do not prove that the intended critical source-adapted observations have bounded \(\Xi\). The overlap operator and the spin-covariance determinant cost differ precisely at this point. The original non-Gaussian conformal-limit problem, its pure-power normalization, full real-mesh limit and complete Möbius covariance remain open.

The complete peer QNB main/review and QAB main/review were read at fixed commit `ed22ecdeca7b5bc0ad36ad5cde4c2b12efe612e0`; their source identities and full strings are preserved in the companion intake. QNB owns the moving-reference norm bridge, including its negative exponent and signed target. This manuscript verifies that same analytic proof for the direct allocation Gaussian channel. QAB owns its prior all-subset factorial summation; PS14–20 replace the discarded replica factor by a marked two-Gaussian product and preserve A. The full GP, NCS and QNC mains were read for comparison after the candidate generating function was derived. GP's finite-degree overlap path uses G squared, while NCS/QNC's all-degree source caps use a different source factor. Their determinant technique is credited. Their complete independent reviews were not newly read for those comparison-only uses, and none of these three results is a mathematical premise here.

Peer PFT/RH and their full independent reviews were fully read before this development. They concern single-spin raw Gaussian observations and their original scopes are preserved in the intake note. They do not enter PS1–24. Neither DSS covariance domination nor PFT's conditional defect modulus is used here. The author did not participate in B12 AP or in the parent coordinator's present two-terminal elimination proof; those are separate developments. Root received the marked-source formula announcement after derivation and supplied no new proof step before this freeze.

No mathematical program, numerical integration, graph scan, symbolic checker or old test replay was run. The two-edge-block calculation and the scalar constants above are exact analytic calculations. Retrieval, JSON preservation and hashing are administrative operations only. Complete independent nonparticipant review of PS1–24 and all unnumbered scopes is pending.
