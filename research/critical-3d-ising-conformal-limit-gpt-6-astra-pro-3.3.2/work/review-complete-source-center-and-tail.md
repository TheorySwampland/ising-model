# Independent audit: complete surplus order, Gaussian center, and full source-cloud tail

Research date: 2026-10-06. Reviewer: amplitude branch, Ising 3.3.2 batch 13. This is a new scratch review. The two reviewed manuscripts and all repository files remain unchanged. No mathematical checker or simulation is used.

## 1. Frozen inputs, verdict, and scope

The complete proof in **SW**, batch13-radial-surplus-center-ward.md, was read and independently derived at SHA256 0e2d2821c9df8bf268aa9b75d2cdd5f5330954262b2e5b002e25e63b6607f6b7, 20,331 bytes, Git blob 12088cb89a2363f00e652cfcf1fc79fa93515f90. The complete final proof in **ST**, batch13-radial-full-list-gaussian-tail.md, was read and independently derived at SHA256 a4dd73cb28951b166a870af5125e1210c263dd698c4b70155ebaaae4017db05c, 12,311 bytes, Git blob ccb703e10d97abc514ee7b14e985f2efc411deb7. The latter is the final formatting-corrected version: the even-order annotation contains ordinary LaTeX text and no carriage-return byte. Its mathematical ST1–ST17 agree with the earlier version independently examined.

**Verdict: SW1–SW32 and ST1–ST17 pass in their stated scope.** The actual surplus probability, both scalar normalizers, label multiplicities, and the variance of the enlarged source are retained. In particular ST's uniform exponential moment has no inverse fourth-defect loss. Its constants depend on the fixed tilt bound and the fixed Gaussian enlargement, not on the numerical value of \(B_N\).

The model is the original infinite-volume, free, zero-field, nearest-neighbor critical Ising state on \(\mathbb Z^3\). The conclusions hold for real \(N\), with the specified lower cutoff when a center asymptotic is used. The proofs do not assume regular variation, a limiting exponent, a positive limiting fourth defect, or any source-shape limit. The source-order auxiliary variables describe one integer and supply no independent-current-component representation.

After doing the independent derivations, the complete root review batch13-review-full-source-gaussian-center.md was read at SHA256 bc8f948eeaa61ce9427b60cf59bcca2f2073787c7ef925f778d1c2ed8d128ce2. Its conclusions agree. Neither that review nor an author's reading report is used in place of the proofs below. The accompanying source JSON records exact bytes, read slices, and retained primary-theorem scope.

## 2. The exact physical numerator, including general-source variance

Let \(f\ge0\) be a nonzero summable source, and set

\[
Y_f=f\cdot\sigma,\quad v_f=EY_f^2,\quad M_f(z)=Ee^{zY_f},
\quad B_f=-\kappa_4(Y_f).
\]

For an ordered even list \(P=(p_1,\ldots,p_m)\), retain every occurrence and reduce only its boundary set
\(A(P)=\triangle_j\{p_j\}\).
The unrooted even ensemble assigns list mass
\[
\frac{z^m\prod_jf(p_j)g_{A(P)}}{m!M_f(z)}
\]
and, given the list, samples the two retained current laws
\(\mu_\varnothing\otimes\mu_{A(P)}\).
The Taylor sum is exactly \(M_f\); in finite volume
\[
g_A\mu_\varnothing(n_0)\mu_A(n_1)
=\frac{w(n_0)w(n_1)}{Z_\varnothing^2}.
\]
There is no residual \(Z_A\) in this expression.

If \(c_i\) counts all source occurrences in the total-current component of \(p_i\), component parity gives \(c_i\ge2\) even. Thus \(S=\sum_i(c_i-2)\ge0\). For distinct indices \(i,j\), ordinary switching gives
\[
g_A P^{\varnothing,A}(p_i\leftrightarrow p_j)
=G(p_i-p_j)g_{A\triangle\{p_i\}\triangle\{p_j\}}.
\tag{R1}
\]
Coincident sites are allowed: the self-connection is certain and the repeated source pair cancels. Selecting two ordered indices contributes \(m(m-1)/m!=1/(m-2)!\). Selecting one contributes \(1/(m-1)!\). Summing the complete residual Taylor series therefore gives
\[
E\sum_i a(p_i)(c_i-1)
=z^2\sum_x a(x)f(x)(Gf)(x),
\]
\[
E\sum_i a(p_i)=z\sum_xa(x)f(x)E_{zf}\sigma_x.
\tag{R2}
\]
Taking the difference, then \(a=1\), proves
\[
D_f(z):=ES=z^2v_f-zM_f'(z)/M_f(z).
\tag{R3}
\]
This independently verifies the general variance coefficient in ST5. In particular the wider Gaussian source used later is not normalized to variance one.

Integrating the current weights at fixed list and index gives
\[
K_{m,i}(P)=g_{A(P)}E^{\varnothing,A(P)}(c_i-2)\ge0.
\]
By R1 it is also exactly
\[
K_{m,i}(P)=\sum_{j\ne i}G(p_i-p_j)
g_{A(P)\triangle\{p_i\}\triangle\{p_j\}}-g_{A(P)}.
\tag{R4}
\]
This expression verifies common integer-translation invariance in the prescribed infinite state. The nonnegative current representation verifies its sign, including repeated occurrences.

The unnormalized surplus mass is consequently
\[
W_f(z)=M_f(z)D_f(z)=z^2v_fM_f(z)-zM_f'(z)
=\sum_{\substack{m\ge4\\m\ {\rm even}}}
\frac{z^m}{m!}\sum_P\prod_j f(p_j)\sum_{i=1}^mK_{m,i}(P).
\tag{R5}
\]
The selected-index probability is this sum divided by \(W_f\), with the conditional current weights still present if the currents have not been integrated out. At \(m=4\), an all-connected component has surplus eight; four coincident occurrences also have surplus eight. Hence the fourth coefficient is \(B_f/6>0\), and \(W_f(z)>0\) for \(z>0\). Two-label components carry zero surplus. None of these statements replaces total-current connectivity by a product of physical component probabilities.

For \(f_N=V_N^{-1/2}w_N\), the differentiated source is
\(\partial_{\log N}f_N=(q_N-k_N)f_N\), with
\(q_N(x)=|x|^2/N^2\) and
\(k_N=\frac12\partial_{\log N}\log V_N\).
The positive pair probability \(\mu_N(x)=f_N(x)(Gf_N)(x)\) has
\(\mu_N(q_N-k_N)=0\). Subtracting the two identities in R2 therefore yields the exact original radial equation
\[
\partial_{\log N}\log M_N(z)
=-D_N(z)\bigl[E_{\mathcal R_{N,z}}q_N(p_I)-k_N\bigr].
\tag{R6}
\]
This verifies both its minus sign and its variance centering before any center approximation.

## 3. The canonical order mixture is exact and relative to surplus mass

For a variance-one positive Ising source the retained scalar product is
\[
M(z)=e^{\gamma z^2/2}\prod_j(1+p_jz^2/2),
\qquad p_j\ge0,\quad \gamma+\sum_jp_j=1,
\qquad B=3\sum_jp_j^2>0.
\tag{R7}
\]
At each bounded fixed source, paired Hadamard factorization supplies this product with no missing variance. The canonical closure permits \(\gamma>0\). It is harmless to retain that coefficient in the calculation; the argument requires no probability law for the residual product.

The weighted Lee–Yang theorem gives imaginary zeros for positive source weights. Spin-flip symmetry cancels the linear entire prefactor, and boundedness of a fixed source gives exponential type. The paired zeros and comparison of the quadratic coefficient give the product and total variance in R7. The own Lee–Yang coordinate proof establishes its fixed-source limit by finite-support approximation and uniform product tails. In particular \(p_j\le1\), \(\sum p_j^2<\infty\), and all differentiations below converge locally uniformly.

Writing \(\lambda=z^2/2\), direct differentiation gives
\[
D(z)=\frac{z^4}{2}\sum_j\frac{p_j^2}{1+p_j\lambda},
\quad
W(z)=\frac{z^4}{2}e^{\gamma\lambda}
\sum_jp_j^2\prod_{k\ne j}(1+p_k\lambda).
\tag{R8}
\]
Multiplying the positive complete-list coefficient by \(s^m\) first gives \(E_{\mathcal R_z}s^m=W(sz)/W(z)\). With
\[
P(J=j)=
\frac{p_j^2/(1+p_j\lambda)}
{\sum_kp_k^2/(1+p_k\lambda)},
\]
the ratio in R8 is the probability generating function of
\[
m=4+2P_0+2\sum_{k\ne J}B_k,
\quad P_0\sim{\rm Pois}(\gamma\lambda),
\quad B_k\sim{\rm Bernoulli}\!\left(\frac{p_k\lambda}{1+p_k\lambda}\right)
\tag{R9}
\]
conditionally independently given \(J\). The Bernoulli sum is almost surely finite since its mean is at most \(\lambda\).

For a direct stochastic comparison, realize \(B_k=\mathbf1_{\{Q_k\ge1\}}\), where \(Q_k\) are independent Poisson variables of means \(\log(1+p_k\lambda)\). Their total mean together with \(P_0\) is at most \(\lambda\). Adding the missing Poisson mean gives, for every \(J\), a Poisson law of mean \(\lambda\). Mixing over \(J\) therefore proves
\[
m\le_{\rm st}4+2{\rm Pois}(z^2/2).
\tag{R10}
\]
This is relative to the actual \(W\); there was no preliminary bound \(S\le m^2\) followed by a division by a small \(D\).

For \(a>0\), \(0<z\le Z\), this supplies
\[
E e^{am}\le
\exp\{4a+(Z^2/2)(e^{2a}-1)\},
\]
and the corresponding exponential tail and polynomial moments. Differentiating R8 gives \(E m=zW'/W\le4+z^2\). Integrating its nonnegative Taylor coefficients gives
\[
\mathfrak a_N(z):=E_{\mathcal R_{N,z}}\frac1m
=\frac1{W_N(z)}\int_0^z\frac{W_N(s)}s\,ds.
\tag{R11}
\]
Since \(1/m\) is decreasing,
\[
\frac14\ge\mathfrak a_N(z)\ge
h(z)=\frac{\lambda-1+e^{-\lambda}}{2\lambda^2}
\ge\frac1{4+z^2}.
\tag{R12}
\]
The first lower bound follows by integrating
\(\frac12\int_0^1u e^{\lambda(u-1)}\,du\); the last is Jensen's inequality for the comparison Poisson variable. The limiting value is \(h(0)=1/4\), and expansion gives \(h(z)=1/4-z^2/24+O(z^4)\). These checks certify SW5–SW15.

One direct full-record corollary can be recorded without a new current theorem. Conditional on \(m=4\), the entire list, two currents, and selected index have exactly the fixed-\(N\) four-label endpoint law \(\mathcal R_{N,0}\): the factor \(z^4/W_N(z)\) cancels in the conditioning. This remains true for complete integer current configurations. With total variation defined as \(\sup_A|P(A)-Q(A)|\), the disjoint source-order sectors therefore give
\[
\|\mathcal R_{N,z}-\mathcal R_{N,0}\|_{\rm TV}
=P_{\mathcal R_{N,z}}(m>4)
\le1-e^{-z^2/2}\le z^2/2.
\tag{R13}
\]
This improves the already retained fixed-\(N\) small-tilt passage to a uniform complete-record statement. It concerns \(z\downarrow0\) at arbitrary \(N\), not the existence of a large-\(N\) four-label or current-shape limit.

## 4. Why the positive fourth root contracts the Gaussian convolution

The critical state is a limit of finite zero-field ferromagnets. The retained marked-pair theorem is
\[
\mathcal T(r,r,a,b):=-\kappa_4(r\cdot\sigma,r\cdot\sigma,
a\cdot\sigma,b\cdot\sigma)\ge0
\tag{R14}
\]
for signed \(r\) and nonnegative \(a,b\). Its specific external input is Ding–Song–Sun, arbitrary-real-field covariance domination, Corollary 1.3 of arXiv:2107.09243v3. At finite graph and fixed marked sites \(a,b\), the scalar function
\[
t\longmapsto {\rm Cov}_{tr}(\sigma_a,\sigma_b)
\]
is analytic and has its maximum at \(t=0\). Its second derivative at zero is the fourth cumulant with the two signed \(r\)-slots. This proves the fixed-pair positive-semidefinite form. Positive contraction over \(a,b\), finite free-volume passage, and \(\ell^1\) source passage give R14. This derives a quadratic assertion from a scalar maximum; it does not infer matrix order from entrywise inequalities.

For \(F(f)=\mathcal T(f,f,f,f)\), \(f\ge0\), one has
\[
D^2F(f)[r,r]=12\mathcal T(r,r,f,f)\ge0.
\]
Thus \(F\) is convex on the positive cone and four-homogeneous. The repeated marked-pair identity supplies
\[
F(f)\ge2\sum_x f(x)^2(Gf)(x)^2\ge2\sum_xf(x)^4.
\tag{R15}
\]
This proves strict positivity for nonzero positive \(f\). It also avoids any assumption that a fourth root of an arbitrary convex function must be convex.

In fact, if \(A=F(f)^{1/4}\) and \(B=F(g)^{1/4}\), convexity applied to
\[
\frac{f+g}{A+B}=
\frac A{A+B}\frac fA+\frac B{A+B}\frac gB
\]
proves \(F(f+g)^{1/4}\le A+B\). Zero-source cases are immediate. Also
\[
\frac d{dt}F(f+tg)=4\mathcal T(f+tg,f+tg,f+tg,g)\ge0
\]
for positive \(g\) and \(f+tg\). Hence the fourth root
\(\mathfrak q(f)=F(f)^{1/4}\) is one-homogeneous, subadditive, and pointwise monotone on the positive cone. No norm statement on signed sources is needed.

If \(p\) is any probability mass function on integer translations, these properties and exact integer stationarity give
\[
\mathfrak q(p*f)\le\sum_y p(y)\mathfrak q(T_yf)=\mathfrak q(f).
\tag{R16}
\]
The covariance norm independently obeys
\[
\|(p*f)\cdot\sigma\|_2
\le\sum_y p(y)\|(T_yf)\cdot\sigma\|_2
=\|f\cdot\sigma\|_2.
\tag{R17}
\]
It is also pointwise monotone on positive sources because \(G\ge0\).
Finite probability mixtures converge in \(\ell^1\) to the full convolution. Spin sums are bounded by their source \(\ell^1\) norms, so moments through four and both source quantities are continuous. The limits occur at each fixed scale. None of these relative contraction statements is asserted uniformly inside nonstationary finite free boxes.

## 5. ST's source-cloud identity and its constants

For \(w_N(x)=e^{-|x|^2/(2N^2)}\), set
\[
S_N=\sum_x w_N(x),\qquad p_N=w_N/S_N,\qquad
g_N=b_Nw_{\sqrt2N},\quad f_N=b_Nw_N.
\]
Completing the square exactly on the lattice gives
\[
(p_N*w_N)(x)
=w_{\sqrt2N}(x)
\frac{\sum_y e^{-|y-x/2|^2/N^2}}{S_N}.
\tag{R18}
\]
The numerator is at least \(cN^3\), uniformly in its center and real \(N\ge1\); the denominator is at most \(CN^3\). For example, reduce the center modulo \(\mathbb Z^3\) to a fixed cell, retain the \(O(N^3)\) lattice points in a cube of side proportional to \(N\) for the lower bound, and compare successive Gaussian shells with their integrals for the upper bound. Both constants are independent of the cell phase. Consequently one numerical \(D\ge1\) satisfies
\[
g_N\le D(p_N*f_N).
\tag{R19}
\]
Using the two contractions R16–R17 with this same \(p_N\) proves simultaneously
\[
v_{g_N}\le D^2,\qquad B_{g_N}\le D^4B_N.
\tag{R20}
\]
The old amplitude \(b_N\) is unchanged. The first inequality is an elementary fixed-width covariance estimate; it needs no infrared estimate or scale-ratio limit.

Let \(Q_N(P)=\sum_j|p_j|^2/N^2\). Each complete list satisfies
\[
\prod_jf_N(p_j)e^{Q_N(P)/4}=\prod_jg_N(p_j).
\]
The coefficients \(K_{m,i}\) in R5 are independent of \(f\). Hence, by the nonnegative full Taylor sum,
\[
E_{\mathcal R_{N,z}}e^{Q_N/4}=\frac{W_{g_N}(z)}{W_{f_N}(z)},\qquad
E_{\mathcal R_{N,z}}e^{\theta m+Q_N/4}
=\frac{W_{g_N}(e^\theta z)}{W_{f_N}(z)}
\quad(\theta\ge0).
\tag{R21}
\]
Both the original MGF and original surplus normalizer occur in \(W_{f_N}=M_{f_N}D_{f_N}\). For the numerator, the correct formula is
\(W_{g_N}=z^2v_{g_N}M_{g_N}-zM_{g_N}'\).
Replacing \(v_{g_N}\) by one, or renormalizing \(g_N\) to a different amplitude without compensating the Taylor variable, would invalidate R21.

For any positive source \(u\), apply the variance-one canonical product to \(Y_u/\sqrt{v_u}\). It gives
\[
D_u(z)=\frac{z^4v_u^2}{2}
\sum_j\frac{p_j^2}{1+v_up_jz^2/2},
\qquad B_u=3v_u^2\sum_jp_j^2.
\]
In particular
\[
0\le D_u(z)\le z^4B_u/6,\qquad
1\le M_u(z)\le e^{v_uz^2/2}.
\tag{R22}
\]
For the original variance-one source, \(p_j\le1\) gives
\[
W_{f_N}(z)\ge
\frac{z^4B_N}{6(1+z^2/2)}.
\tag{R23}
\]
By R20–R22,
\[
W_{g_N}(e^\theta z)\le
\frac{D^4B_N e^{4\theta}z^4}{6}
\exp\!\left[\frac{D^2e^{2\theta}z^2}{2}\right].
\]
The \(B_Nz^4\) cancels against R23, with no lower rate for \(B_N\):
\[
\boxed{
E_{\mathcal R_{N,z}}e^{\theta m+Q_N/4}
\le D^4e^{4\theta}(1+Z^2/2)
\exp\!\left[\frac{D^2e^{2\theta}Z^2}{2}\right],
\quad N\ge1,\quad 0<z\le Z.
}
\tag{R24}
\]
This verifies ST3, ST8, ST12, ST15, and ST17 with one common constant. It also shows uniformity as \(z\downarrow0\). The proof uses R14 and its positive-cone consequences; it does not use the nonzero-field Loewner comparison needed for SW29's separate proof.

On \(\max_j|p_j|>RN\), \(Q_N>R^2\), proving the tail \(C_Ze^{-R^2/4}\). If \(\bar p=m^{-1}\sum_jp_j\), then
\[
\sum_j|p_j-\bar p|^2/N^2\le Q_N,\qquad
\max_{i,j}|p_i-p_j|^2/N^2\le2Q_N.
\]
Thus the centered full radius and squared diameter have exponential parameters \(1/4\) and \(1/8\), respectively. All fixed moments follow. For any \(r\ge0\), \(\theta>0\), and \(0\le\alpha<1/4\),
\[
Q_N^r e^{\alpha Q_N}\mathbf1_{\{m>K\}}
\le C_{r,\alpha}e^{-\theta K}e^{\theta m+Q_N/4},
\]
so R24 supplies uniform exponentially decaying source-order truncation even with these complete-list spatial weights. No conditional independence of order and spatial geometry is used.

### Limit passage for the unbounded observable

For a fixed finite list, the retained critical-current construction passes the finite-box source identities by finite marked-component localization. The finite-source component result is used here, with boundary \(A(P)\), not an IIC theorem or a growing-source statement. Once these \(K_{m,i}\) are defined in the infinite state, fix real \(N,z\) and increase finite source cutoffs with the same \(b_N\). Every term of R5 increases for either \(f_N\) or \(g_N\). The scalar expression for \(W\) converges because \(\ell^1\) convergence bounds the underlying spin sums deterministically and passes their MGFs, derivatives, variances, and moments.

Thus both positive series have the finite limits \(W_{f_N}(z)\) and \(W_{g_N}(z)\). Their denominator is strictly positive. Tonelli and monotone convergence establish R21, and R24 proves the unbounded exponential moment finite. Prior uniform integrability of \(e^{Q_N/4}\) has not been assumed to prove its own bound. Fixed-list critical passage precedes source summation; neither limit is exchanged with \(N\to\infty\).

## 6. The common-center law and the uniform error

Under the actual list/index marginal, the weight is
\[
\frac{z^m b_N^m}{m!W_N(z)}K_{m,i}(P)
\exp\!\left[-\frac1{2N^2}\sum_j|p_j|^2\right].
\]
Write \(p_1=x\), \(r_1=0\), \(r_j=p_j-p_1\), and
\(\bar r=m^{-1}\sum_jr_j\). The map from lists to \((x,r)\) is a bijection; collisions cause no additional multiplicity factor. At fixed \(m,r,i\),
\[
\sum_j|x+r_j|^2=m|x+\bar r|^2+\sum_j|r_j-\bar r|^2.
\]
By R4 all current coefficients are independent of \(x\). Therefore \(C=x+\bar r\) has exactly the discrete Gaussian law on \(\mathbb Z^3+\bar r\) with weights \(e^{-|C|^2/(2s)}\), \(s=N^2/m\).

Let \(c_s(a)=EC\) and \(v_s(a)=E|C-c_s(a)|^2\) for that phase. Conditional variance decomposition proves
\[
E[q_N(p_i)\mid m,r,i]
=\frac{v_s(\bar r)}{N^2}
+\frac{|r_i-\bar r+c_s(\bar r)|^2}{N^2}.
\tag{R25}
\]
The discrete mean is retained exactly. A phase-dependent cross term has not been erased by symmetry.

For \(s\ge1\), Poisson summation gives
\[
\Theta_s(a)=(2\pi s)^{3/2}
\sum_{k\in\mathbb Z^3}e^{-2\pi^2s|k|^2}e^{2\pi i k\cdot a}.
\]
The sum after its unit term, with any fixed \(a\)-derivative, is \(O(e^{-cs})\) uniformly in \(a\). The positive denominator is bounded below uniformly after removal of the prefactor: this follows already by bounding the absolute nonzero-mode sum at \(s=1\) below one, and it only decreases for larger \(s\). Differentiating the positive original sum gives
\[
c_s=-s\nabla\log\Theta_s,\qquad
{\rm Cov}(C)=sI+s^2\nabla^2\log\Theta_s.
\]
Hence \(|v_s-3s|\le Cs^2e^{-cs}\).

For \(0<s\le1\), factor the coordinates and reduce each phase to \([-1/2,1/2]\). Dividing a one-dimensional second-moment numerator by the weight at \(a\), an integer \(k\) has relative weight at most
\(e^{-(k^2-|k|)/(2s)}\).
The three terms \(k=0,\pm1\) have bounded positions and bounded relative weights; for \(|k|\ge2\) the resulting second-moment series is bounded by a summable series independent of \(s,a\). This proves \(v_s\le C(1+s)\) on all \(s>0\), with no small denominator assumption.

Now split the physical surplus law at \(m\le N\), for real \(N\ge8\). On that event \(s\ge N\) and
\[
\left|\frac{v_{N^2/m}}{N^2}-\frac3m\right|
\le C\frac{N^2}{m^2}e^{-cN^2/m}\le Ce^{-c'N}.
\]
On \(m>N\), the all-\(s\) estimate bounds the error by \(C/N\). R10 supplies an exponentially small probability of this event, uniformly on \(z\le Z\). Thus
\[
E_{\mathcal R_{N,z}}\frac{v_{N^2/m}(\bar r)}{N^2}
=3\mathfrak a_N(z)+\epsilon_N^{\rm cen}(z),
\quad |\epsilon_N^{\rm cen}(z)|\le C_Ze^{-cN}.
\tag{R26}
\]
There is no division by \(B_N\) at any point.

Define the internal-radius mean using the second term of R25:
\[
\mathfrak j_N(z)=E_{\mathcal R_{N,z}}
\frac{|r_I-\bar r+c_{N^2/m}(\bar r)|^2}{N^2}\ge0.
\]
It is finite by R24, or by the independently retained positive selected-mark moment identity used in SW. The first route is logically independent of the center proof. Averaging R25 yields
\[
\mathfrak q_N(z)=3\mathfrak a_N(z)+\mathfrak j_N(z)
+\epsilon_N^{\rm cen}(z)
\ge3h(z)-C_Ze^{-cN}.
\tag{R27}
\]
Combining R6 and R27 proves SW24–SW26 with the original variance centering. The four-label zero-tilt case has \(m=4\), so its center error is \(O(e^{-cN^2})\) and the lower bound is \(3/4\). That endpoint was already retained in the unit and is not a new four-label theorem.

## 7. Separate checks of SW's weighted proof and heat consequence

ST already controls the entire list, and hence every selected-label moment. The proof actually written in SW28–SW31 can nevertheless be certified independently.

Let \(L_f(t)=G-{\rm Cov}_{tf}(\sigma)\). Arbitrary-field scalar domination makes its entries nonnegative. The own fourth-cumulant matrix proof also derives positive-field Loewner order: augment a finite graph by two marked spins with couplings producing aligned field \(H\) and opposite field \(h\), use the Schur complement of the marked-pair PSD matrix, and obtain
\({\rm Cov}_h\succeq{\rm Cov}_H\) when \(H\ge|h|\).
In particular \(0\le f\le u\) implies \(L_f(t)\preceq L_u(t)\).

For \(a=(1+q_N)^r\), choose
\(u=C_r b_Nw_{\sqrt2N}\ge af_N,f_N\).
R19 and positive-cone monotonicity give \(B_u\le C'_rB_N\). The selected surplus measure obeys
\[
\nu_{N,z}(a)
=z\int_0^z(af_N)^{\mathsf T}L_{f_N}(t)f_N\,dt.
\]
The valid order of comparison is
\[
(af_N)^{\mathsf T}L_{f_N}(t)f_N
\le u^{\mathsf T}L_{f_N}(t)u
\le u^{\mathsf T}L_u(t)u.
\tag{R28}
\]
The first inequality is entrywise with positive vectors; only the second is a quadratic-form comparison. A bilinear Loewner comparison has not been presumed.

For an unnormalized scalar source, write the product as
\(M_u(t)=e^{\gamma_u t^2/2}\prod_j(1+\lambda_jt^2)\).
Its variance loss is
\[
u^{\mathsf T}L_u(t)u
=2t^2\sum_j\frac{\lambda_j^2(3+\lambda_jt^2)}
{(1+\lambda_jt^2)^2}
\le6t^2\sum_j\lambda_j^2
=\frac{t^2B_u}{2}.
\]
Integration gives \(\nu_{N,z}(a)\le z^4B_u/6\). Dividing by
\(D_N\ge B_Nz^4/[6(1+z^2/2)]\) proves SW30. Cauchy–Schwarz with the \(2r\)-moment and R10 proves SW31; polynomial \(m\)-weights follow by Hölder. The stronger ST argument avoids this extra field-order input, but it does not make SW's use of that input invalid.

For the heat consequence, the retained exact normalized heat computation gives
\[
\partial_{\log N}\log M_N(z)
=-(3-k_N)D_N(z)+z^2\mathcal L_N(z)
+\varepsilon_N^{\rm heat}(z),
\quad
|\varepsilon_N^{\rm heat}(z)|\le C_Zz^4e^{-cN}.
\]
The source normalization is at center zero; the center-periodic MGF error has its quadratic coefficient canceled. Its sign and the coefficient of \(z^2\) agree with the complete original derivation. Comparing to R6 gives
\[
\mathfrak q_N(z)=3-\frac{z^2\mathcal L_N(z)}{D_N(z)}
-\frac{\varepsilon_N^{\rm heat}(z)}{D_N(z)}.
\tag{R29}
\]
The mean of each signed gradient source is zero under the radial positive field, by coordinate reflection. Positive-field Loewner order then implies \(\mathcal L_N(z)\ge0\). Using R23 without its extra MGF factor, and the lower radius bound R27, yields exactly
\[
0\le\frac{z^2\mathcal L_N(z)}{D_N(z)}
\le3-3h(z)+C_Ze^{-cN}+C_Ze^{-cN}/B_N.
\tag{R30}
\]
The two factors \(z^4\) cancel in the heat error; the estimate is uniform down to zero tilt.

### An elementary sufficient lower bound for this particular error

SW correctly invokes the retained stronger native Binder lower bound to absorb the final reciprocal in R30. That dependence can be reduced for this step alone. R15 and Gaussian lattice sums give
\[
B_N\ge2V_N^{-2}\sum_xw_N(x)^4,\quad
V_N\le\left(\sum_xw_N(x)\right)^2\le C N^6,\quad
\sum_xw_N(x)^4\ge cN^3
\]
for every real \(N\ge1\). Therefore
\[
B_N\ge cN^{-9},\qquad
e^{-c_0N}/B_N\le C N^9e^{-c_0N}\le C'e^{-c_1N}
\tag{R31}
\]
for any fixed \(0<c_1<c_0\), after changing the constant. This elementary native bound suffices for the exponential-error absorption in SW27. It supplies no positive limiting Binder defect and does not replace the deeper lower bound in arguments needing its actual exponent. No change to the frozen manuscript is necessary.

## 8. Exact remaining obstruction and source audit boundaries

The center error in R27 contributes an absolutely integrable term to the logarithmic-scale flow, because \(D_N(z)\le z^4B_N/6\le z^4/3\). For each fixed determining positive tilt \(z\), the remaining primitive is precisely
\[
\int^\infty D_N(z)
\bigl[3\mathfrak a_N(z)+\mathfrak j_N(z)-k_N\bigr]\,\frac{dN}{N}.
\tag{R32}
\]
The retained analytic determining-family argument makes convergence of these signed integrals equivalent to convergence of the normalized Gaussian scalar along all real scales. R11 specifies the source-order term through the same scalar law; R27 gives a nonnegative internal-radius term; R24 gives uniform integrability of the complete source cloud. None compares \(3\mathfrak a_N+\mathfrak j_N\) to \(k_N\) with a convergent signed error. Tail bounds do not provide a scale-to-scale contraction or select a unique shape distribution.

The variance amplitude remains a separate condition: one still needs a fixed exponent and a Cauchy centered variance primitive. Nothing in SW or ST establishes regular variation, that primitive, a surviving non-Gaussian scalar limit, the full joint field law, or OS/Möbius covariance. The two manuscripts add actual finite-scale structure and remove specific normalization and truncation losses. They do not resolve the original scaling-limit problem.

The retained manuscripts freshly examined for this review are the complete even-surplus proof, the complete marked-pair matrix/cone proof, the complete weighted-surplus comparison, Sections 1–2 of the Lee–Yang coordinate proof, Sections 1–6 of the Gaussian heat proof, and Sections 5–7 of the positive-tilt radial proof. The latter three are section readings, not claims of fresh full-manuscript reads. The full SW and ST source manifests were also read.

The relevant external inputs are the weighted Lee–Yang theorem, ordinary switching and fixed-finite-source critical-current construction, and Ding–Song–Sun's arbitrary-field scalar covariance domination. The DSS Theorem 1.1 induction, Lemma 2.1 algebra, and Corollary 1.3 differentiation were already independently read in full by this reviewer during the batch-13 cycle-cut audit; the marked-pair derivative and cone consequences are freshly rederived above. The fixed-source current passage uses the finite-source, subcritical/critical component statement checked earlier in the same batch against Aizenman–Duminil-Copin, arXiv:1912.07973v4, Section 3.2. No new IIC, infinite colored component, growing-source, or arbitrary signed-source positivity theorem is inferred. The foundational Lee–Yang theorem is retained explicitly; the current review freshly audits the paired product, source passage, and every canonical deduction needed here rather than claiming a new proof of that classical theorem.

Primary links: [Ding–Song–Sun, v3](https://arxiv.org/html/2107.09243v3), [Aizenman–Duminil-Copin, v4](https://arxiv.org/html/1912.07973v4), and the retained finite-graph weighted Lee–Yang reference [Srivastava–Szegedy, v1](https://arxiv.org/html/1407.5991v1). Exact local fingerprints and reading scopes are preserved in the companion source JSON.
