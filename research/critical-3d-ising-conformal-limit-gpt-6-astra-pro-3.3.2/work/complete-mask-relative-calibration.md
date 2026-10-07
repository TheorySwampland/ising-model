# Relative fourth-deficit calibration over the full small-strength interval

Research batch 24. Unit Ising 3.3.2. The original critical infinite-volume free Ising law, full Gaussian source and independent observation mask are those of [complete-mask-cubic-gain](complete-mask-cubic-gain.md). Source widths N are real. This note determines the leading variance of that same cubic trial, uniformly for every sufficiently small positive observation strength. At the many-observation schedule α=N^(−1/4), its gain calibrates the square of the original fourth deficit with a relative, logarithmically integrable error.

The result strengthens the variance comparison in CG27–CG31. It still permits the original fourth deficit to tend to zero. No positive limiting fourth amplitude, Gaussian observation law, or continuum posterior limit is obtained.

## 1. Retained experiment and precise input

The CG source used here has 22,876 bytes, SHA-256 `046245ff4b54a512739b47fbade1ccceccee9ba16d83e073c3e19d2144558e3e`, Git blob `928d5da185b7ce6eddb3fa32dbb8e68ee253c194`. Its full CG1–CG34 proof was independently reconstructed in [review-complete-mask-cubic-gain](review-complete-mask-cubic-gain.md). The covariance-controlled event, conditional three-site estimate and relative fourth-tensor signal retain that source's authorship. The full weighted bubble is BG11 of [bulk-gaussian-reveal-calibration](bulk-gaussian-reveal-calibration.md), SHA-256 `4940a7679536b0299ad182814154d2081247eb3775b2425e683ae11775a9e3ef`. The exact three-observation projection and absent-site normalization are already used in RT19–RT24 of [rare-three-site-selfsource-calibration](rare-three-site-selfsource-calibration.md), SHA-256 `54f4fae64e0051aef190be9fe3dbf89eda43398872fdc9893ff05958f0bb5b61`. Their original current, susceptibility, finite-energy and Binder-rate dependencies are unchanged.

Use the following notation from CG:

\[
w_x=e^{-|x|^2/(2N^2)},\quad W=\sum_xw_x,\quad
\lambda=(G*w)(0),\quad V=\sum_{x,y}w_xw_yG(x-y),
\]
\[
a_x=w_x/\sqrt V,\quad X=\sum_xa_x\sigma_x,\quad EX^2=1,
\quad F_x=E[X\sigma_x],\quad B=-\kappa_4(X)>0,
\]
\[
\gamma=\lambda/W,\qquad r=V/(\lambda W),\qquad
t_x=\alpha w_x/\lambda,\quad \pi_x=t_x/(1+t_x).
\tag{CM1}
\]

Let ξ be independent Bernoulli mask bits with these original probabilities, independent of the spins. Write \(\mathscr B=\{x:\xi_x=1\}\), J=|\(\mathscr B\)| and m=Σπ≤α/γ. On every finite mask, P_B is the exact orthogonal projection onto all its individual observed spins, and L_B=P_BX. Set c_x=a_x/π_x and

\[
U^0_{\mathscr B}
=\sum_{i,j,k\ \mathrm{distinct}}
       \xi_i\xi_j\xi_k c_ic_jc_k\sigma_i\sigma_j\sigma_k,
\qquad U_{\mathscr B}=(I-P_{\mathscr B})U^0_{\mathscr B}.
\tag{CM2}
\]

The sum is ordered. Its residual is the same as that of \((\sum_{i\in\mathscr B}c_i\sigma_i)^3\), since all repeated-label terms are linear. With the same η>0 as CG3, use the same mask-only good event

\[
\mathsf G=
\left\{\max_{z\in\mathscr B}
       \sum_{x\in\mathscr B\setminus\{z\}}G(z-x)
       \le q_0\right\},\qquad q_0=1-\eta/2.
\]
\[
b=E[\mathbf1_{\mathsf G}(X-L_{\mathscr B})U^0_{\mathscr B}],
\qquad S=E[\mathbf1_{\mathsf G}U_{\mathscr B}^2],
\qquad \mathfrak G_{N,\alpha}=b^2/S.
\tag{CM3}
\]

The expectation combines the mask and the original spin law. The last quantity is the exact gain of the CG scalar cubic correction over the complete original mask-linear optimum. The linear baseline on a bad mask is unchanged.

For one common real-scale tail the retained estimates are

\[
c\le r\le1,\quad W\asymp N^3,\quad
cN^{-5/3}\le\gamma\le CN^{-1},\quad
\sup_xF_x\le C\sqrt\gamma,\quad G_I\succeq\eta I,
\]
\[
\sup_y\sum_xw_xG(x-y)^2\le CN,\qquad
\sum_{x,y}w_xw_yG(x-y)^2\le CNW,
\qquad B^{-1}\le N^{3/4}\log(2+N).
\tag{CM4}
\]

Fix α₀>0 small enough for CG. For R=ceil(N^(1/12)), conditioning on any three distinct sites of mutual distances greater than 4R gives

\[
P(\mathsf G^c\mid i,j,k\in\mathscr B)
\le p_N\le CN^{-1/2},\qquad0<\alpha\le\alpha_0,
\tag{CM5}
\]

after enlarging that common tail. This absorbs the exponentially small term in CG14. The already proved signal estimate CG23–CG24 is

\[
\left|\frac bB+1\right|
\le C\left(\alpha+N^{-1/4}\log(2+N)\right).
\tag{CM6}
\]

The threshold in each retained assertion can be chosen independent of α in (0,α₀]. The new variance proof below is also uniform in that full interval.

## 2. A sharp upper bound from independent mask components

Put ζ_i=ξ_i/π_i−1. Conditional on the spins, these variables are centered and independent, and

\[
\theta_i:=a_i^2E\zeta_i^2
=a_i^2\frac{1-\pi_i}{\pi_i}
=\frac{\lambda}{\alpha V}w_i,
\qquad \beta:=\sum_i\theta_i=\frac1{\alpha r}.
\tag{CM7}
\]

Here β is a mask variance parameter and is not the Ising inverse temperature. Expand U⁰ using ξ_i/π_i=1+ζ_i. Different sets of ζ indices are orthogonal in the mask expectation, even after averaging the spin law. For index sets of size 0,1,2,3 their coefficients are respectively

\[
\begin{aligned}
&\sum_{i,j,k\ \mathrm{distinct}}a_ia_ja_k\sigma_i\sigma_j\sigma_k,\\
&3a_i\sigma_i
    \sum_{j,k\ \mathrm{distinct},\ j,k\ne i}a_ja_k\sigma_j\sigma_k,\\
&6a_ia_j\sigma_i\sigma_j
    \sum_{k\notin\{i,j\}}a_k\sigma_k\quad(i<j),\\
&6a_ia_ja_k\sigma_i\sigma_j\sigma_k\quad(i<j<k).
\end{aligned}
\tag{CM8}
\]

All a_i are nonnegative. After squaring each coefficient, every spin moment is an even zero-field ferromagnetic moment and is nonnegative. Dropping restrictions on the summation indices therefore gives the actual Ising moment upper bounds EX⁶≤15, EX⁴≤3 and EX²=1. The four contributions to E(U⁰)² are bounded by

\[
15,\qquad27\beta,\qquad
36\sum_{i<j}\theta_i\theta_j\le18\beta^2,\qquad
36\sum_{i<j<k}\theta_i\theta_j\theta_k\le6\beta^3.
\]
\[
\boxed{\quad
S\le E(U^0)^2\le6\beta^3+18\beta^2+27\beta+15.
\quad}
\tag{CM9}
\]

The first inequality uses conditional projection contraction and then discards the good indicator. Dividing by 6β³ gives the uniform upper estimate

\[
\frac{S}{6r^{-3}\alpha^{-3}}\le1+C\alpha.
\tag{CM10}
\]

These statements may first be proved on a finite observation window, with the original coefficients a and variance V. Its partial source has variance at most one, so the same even-moment constants apply. Section 6 below gives the passage to the full mask.

## 3. Lower bound before projection and the projection cost

In the direct expansion of E[1_G(U⁰)²], every pair of unordered cubic terms has a nonnegative spin expectation and a nonnegative mask coefficient. Retain only equal triples, whose squared spin product is one. Since the ordered coefficient of an unordered triple is six, this gives

\[
E[\mathbf1_{\mathsf G}(U^0)^2]
\ge36\sum_{i<j<k}
     \prod_{x\in\{i,j,k\}}\frac{a_x^2}{\pi_x}
     P(\mathsf G\mid i,j,k\in\mathscr B).
\tag{CM11}
\]

Restrict to mutual distances greater than 4R and apply CM5. Use a_x²/π_x=(λ/(αV))w_x(1+t_x)≥(λ/(αV))w_x. The total ordered weight is W³, while the weight having a designated near pair is at most CR³W². There are six orders for every distant unordered triple. Hence

\[
E[\mathbf1_{\mathsf G}(U^0)^2]
\ge6\beta^3(1-p_N)(1-CR^3/W).
\tag{CM12}
\]

This bound concerns the original independent mask under conditional inclusion. It does not assert independence after restriction to the good event.

To subtract the exact linear projection, define the nonnegative mask function

\[
T_{\mathscr B}=\sum_{i\ne j}\xi_i\xi_jc_ic_jG(i-j),
\qquad F_c(z)=\sum_{i\in\mathscr B}c_iG(z-i),
\qquad h_z=E_\sigma[\sigma_zU^0_{\mathscr B}].
\tag{CM13}
\]

The actual fourth-moment pairing bound, allowing z to equal a cubic index, gives

\[
0\le h_z\le3F_c(z)T_{\mathscr B}.
\tag{CM14}
\]

Indeed, the three pairings give equal bounds after permuting the ordered triple; removing its restrictions leaves F_c(z) times the off-diagonal pair sum T. On the good event F_c(z)≤2 sup_i c_i≤C√γ/α for every z∈\(\mathscr B\). The finite covariance lower bound therefore implies

\[
E_\sigma(P_{\mathscr B}U^0)^2
=h^{\mathsf T}G_{\mathscr B}^{-1}h
\le\eta^{-1}\sum_{z\in\mathscr B}h_z^2
\le C\gamma\alpha^{-2}JT_{\mathscr B}^2
\quad\text{on }\mathsf G.
\tag{CM15}
\]

We require only two elementary mask moment estimates for T. In T², two ordered off-diagonal edges have four, three or two distinct endpoints. The four-endpoint contribution is at most (Σa_i a_jG(i−j))²=1. The three-endpoint contribution is at most

\[
4\sum_i\frac{a_i^2}{\pi_i}F_i^2
\le C\frac{\lambda}{\alpha V}\sum_iw_iF_i^2
\le C\gamma/\alpha.
\]

The two-endpoint contribution is at most

\[
2\sum_{i\ne j}\frac{a_i^2a_j^2}{\pi_i\pi_j}G(i-j)^2
\le C\left(\frac{\lambda}{\alpha V}\right)^2NW
\le CN^{-2}\alpha^{-2}.
\]

Here sup t_i≤1 holds uniformly on a sufficiently large tail. Thus

\[
ET^2\le C(1+\gamma/\alpha+N^{-2}\alpha^{-2}).
\tag{CM16}
\]

Every mask monomial in T² has nonnegative coefficient and contains at most four distinct selected sites. For any such set A, independence gives

\[
E[J\xi_A]=\left(|A|+\sum_{x\notin A}\pi_x\right)E\xi_A
\le(m+4)E\xi_A.
\]

Apply this term by term to obtain E[JT²]≤(m+4)ET². With
\(D=E[\mathbf1_{\mathsf G}E_\sigma(P_{\mathscr B}U^0)^2]\),
CM15–CM16 and m≤α/γ yield

\[
\begin{aligned}
\frac{D}{6\beta^3}
&\le C(\alpha^2+\alpha\gamma)
       (1+\gamma/\alpha+N^{-2}\alpha^{-2})\\
&\le C\big[(\alpha+\gamma)^2
                 +N^{-2}(1+\gamma/\alpha)\big].
\end{aligned}
\tag{CM17}
\]

The bound is used after taking absolute upper estimates and dropping the good indicator in ET². No sign or positivity of G_B^(−1) is assumed. Conditional projection orthogonality gives the exact equality

\[
S=E[\mathbf1_{\mathsf G}(U^0)^2]-D.
\tag{CM18}
\]

For α≥γ/N, CM17 is at most C(α²+N^(−1)), because γ≤CN^(−1). Together with CM10, CM12 and R³/W≤CN^(−11/4), this proves

\[
\left|\frac{S}{6r^{-3}\alpha^{-3}}-1\right|
\le C(\alpha+N^{-1/2}),
\qquad \gamma/N\le\alpha\le\alpha_0.
\tag{CM19}
\]

## 4. The remaining small strengths

For 0<α≤γ/N, the original full-mask mean satisfies m≤N^(−1). Retain only the event that exactly three sites I={i,j,k} are selected. Put

\[
z_I=(G(j-k),G(i-k),G(i-j))^{\mathsf T},\qquad
v_I=1-z_I^{\mathsf T}G_I^{-1}z_I.
\tag{CM20}
\]

This is exactly the variance of σ_iσ_jσ_k after projecting on those three spins; 0≤v_I≤1 and 1−v_I≤η^(−1)Σ_pairs G². Let \(\mathsf G_I\) be the deterministic good rule for that three-site mask. If it fails, some row has two off-diagonal entries whose sum exceeds q₀. Therefore Σ_pairs G²≥q₀²/2. Combining the good and bad cases gives

\[
0\le1-\mathbf1_{\mathsf G_I}v_I
\le C_\eta\sum_{\{x,y\}\subset I}G(x-y)^2.
\tag{CM21}
\]

There is one actual absent-site product. The exact three-site contribution to S is

\[
S_3=36\left(\frac{\lambda}{\alpha V}\right)^3
\sum_{i<j<k}w_iw_jw_k\,
\mathbf1_{\mathsf G_I}v_I
\prod_{x\in I}(1+t_x)
\prod_{y\notin I}(1-\pi_y).
\tag{CM22}
\]

The last product is at least 1−m, and the first product is at least one. The weighted covariance-square loss in CM21 obeys

\[
\sum_{i<j<k}w_iw_jw_k
   \sum_{\{x,y\}\subset I}G(x-y)^2
\le CW\sum_{i,j}w_iw_jG(i-j)^2
\le CNW^2.
\tag{CM23}
\]

Also 6Σ_{i<j<k}w_iw_jw_k=W³[1+O(N^(−3))]. Dividing CM22 by 6β³, using CM23 and W comparable to N³, gives

\[
\frac S{6\beta^3}\ge\frac{S_3}{6\beta^3}
\ge1-C(N^{-2}+m)
\ge1-CN^{-1}.
\tag{CM24}
\]

This covers all remaining strengths with the same scale threshold. It uses no three-site approximation for the target signal; that signal is still the exact full-mask b controlled by CG. The three-site sector is only a lower bound for the variance in this small-strength part of the proof.

## 5. Uniform leading variance and relative gain

Combining CM10, CM19 and CM24 proves that there are constants α₀>0, N₀ and C, independent of α, such that for every real N≥N₀ and every 0<α≤α₀,

\[
\boxed{\quad
\left|\frac{S_{N,\alpha}}{6r_N^{-3}\alpha^{-3}}-1\right|
\le C(\alpha+N^{-1/2}).
\quad}
\tag{CM25}
\]

CM25 uses the retained two-point, finite-energy, even-moment and conditional-mask estimates. It does not use the Binder lower rate in CM4. That lower rate enters CM6 when its additive repeated-leg error is divided by B, and hence enters the relative gain statement below.

Reduce α₀ and enlarge N₀ if necessary to make the relative variance error at most one half. In particular S>0 uniformly in the stated range. Inserting CM6 into the exact gain b²/S gives

\[
\boxed{\quad
\left|\frac{6r_N^{-3}\alpha^{-3}\mathfrak G_{N,\alpha}}{B_N^2}-1\right|
\le C\left(\alpha+N^{-1/4}\log(2+N)\right),
\qquad N\ge N_0,\quad0<\alpha\le\alpha_0.
\quad}
\tag{CM26}
\]

This is relative calibration of the same particular cubic predictor over the entire original linear baseline. For a fixed α, its retained relative error is O(α) as N grows; taking any α_N→0 gives an error tending to zero. The estimate is simultaneous in α, so this conclusion requires no new N-dependent threshold.

For the many-observation choice α_N=N^(−1/4),

\[
\left|\frac{6r_N^{-3}\alpha_N^{-3}\mathfrak G_{N,\alpha_N}}{B_N^2}-1\right|
\le CN^{-1/4}\log(2+N),
\]
\[
\int_{N_0}^{\infty}
\left|\frac{6r_N^{-3}\alpha_N^{-3}\mathfrak G_{N,\alpha_N}}{B_N^2}-1\right|
\frac{dN}{N}<\infty.
\tag{CM27}
\]

The actual mask and jump estimates CG33 remain

\[
cN^{3/4}\le E|\mathscr B_N|\le CN^{17/12},\qquad
\sup_i c_i\le CN^{-1/4}\longrightarrow0.
\tag{CM28}
\]

Thus the leading-constant calibration is also available when the number of observations diverges and the individual raw-record coefficients vanish. Those two properties do not identify a Gaussian record or the continuum limit of a mask-dependent projection.

## 6. Infinite support, attribution and unresolved amplitude

The full experiment and its fixed-N limiting order are the ones established in CG34 and its following paragraphs. At each fixed N and α, J has exponential moments, the source is absolutely summable, and sup c_i is finite. Thus U⁰ has squared norm bounded by a sixth-count moment, while projections contract the conditional spin L² norm. The mask restrictions to growing finite windows eventually equal the full realized mask. Count-moment domination gives the L² passage in CM8–CM10 and in the projected norms. At this already constructed full-mask law, the nonnegative countable sums in CM11, CM16 and CM22–CM23 are justified by Tonelli, with the full-mask conditional good probabilities and absent-site products fixed. The window passage uses domination, not monotonicity of a changing good event or absent-site product. The exact good rule uses the original infinite covariance throughout.

One may first perform finite free-box calculations for a fixed observation window and fixed N,α, keeping V, λ and π fixed. Finite-site moments and inverses converge, and an optional source truncation is removed through its deterministic ℓ¹ tail. The observation window then increases. Real-scale and varying-strength conclusions follow only after this fixed-scale construction. The variance estimates are uniform in the resulting parameters; they do not require a simultaneous box/mesh limit.

The new step is the leading variance calculation from orthogonal independent-mask components, positive matching-triple terms, the actual pair-sum projection bound, and the two strength ranges. The three-site residual and its exact normalization retain RT provenance. The conditional whole-mask estimate and self-source fourth signal retain CG provenance, including its attribution to earlier row-control mechanisms. No new original susceptibility or Binder lower bound is claimed.

CM26 does not lower-bound B_N independently of a measured gain. It therefore supplies no positive macroscopic fourth amplitude. Its two-sided relative estimate is for the stated scalar cubic trial; it is not an upper bound for the complete degree-three optimum or full nonlinear posterior. The original fixed-power field normalization, full-law uniqueness and special conformal covariance remain unresolved. No such conclusion follows by replacing the original mask with a hypothetical Gaussian record.
