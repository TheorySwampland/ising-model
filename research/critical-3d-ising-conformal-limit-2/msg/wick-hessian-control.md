# All-degree covariance-Wick control on a plane

Date: 2026-10-06. Author: Lacia, source-frontier route, with the research lead and scale route contributing the score-entropy and coefficient arguments. This note uses the established matched likelihood and output log-Sobolev bounds in [matched-sobolev-audit.md](matched-sobolev-audit.md). Its principal argument excludes **pair-diagonal concentration at every fixed unmarked covariance-Wick degree**. Under the stated Gaussian positive-envelope moment hypothesis, every such tensor therefore converges strongly to zero in spatial \(L^2\). A separate diagonal-rescaling argument gives the explicit triple-collision bound (4), including an unchanged source mark. The proof does not establish a pointwise cycle-cover inequality. Two independent full reviews passed: [the physical Hessian audit](wick-hessian-review.md) and [the all-degree control audit](wick-cycle-review.md).

## Statement

Let \(Q_{a,i}\) be disjoint full lattice squares of side \(a\). Let their observed union \(D_a\) lie in a fixed bounded patch \(D\subset\mathbb R^2\), and extend every step kernel by zero to \(D\). This convention retains full cell area \(a^2\), including at the boundary. Consider the native diagonal readout

\[
X_{a,i}=b_{a,i}\sigma_i,\qquad b_{a,i}\ge0,
\qquad K_a=\mathbb E X_aX_a^{\mathsf T}.
\tag{1}
\]

The spins are the zero-field marginal of a pair ferromagnet, with hidden spins retained. Identify the coordinate basis with \(a^{-1}\mathbf1_{Q_{a,i}}\) in \(L^2(D)\). Assume the resulting covariance step kernel satisfies

\[
0\le k_a(z,w)\le C(|z-w|+a)^{-p},
\qquad 1<p<\frac43.
\tag{2}
\]

Define the **unwhitened** covariance-Wick tensors by

\[
\mathbb E\exp\{v\cdot X_a-\tfrac12v^{\mathsf T}K_av\}
=\sum_{n\ge0}\frac1{n!}\mathcal T_{a,n}:v^{\otimes n}.
\tag{3}
\]

Their step kernels \(t_{a,n}\in L^2(D^n)\) have value \(a^{-n}(\mathcal T_{a,n})_{i_1\cdots i_n}\) on a product of cells. This identification is isometric, so \(\|t_{a,n}\|_2=\|\mathcal T_{a,n}\|_F\).

For \(n\ge3\), let \(E_{n,\varepsilon}\subset D^n\) be the configurations having three distinct **label positions** whose spatial diameter is at most \(\varepsilon\). Repeated physical sites are allowed. Then, for each fixed \(n\),

\[
\boxed{\quad
\sup_{0<a\le\varepsilon}\int_{E_{n,\varepsilon}}
|t_{a,n}|^2\le C_n\varepsilon^{4-3p},
\qquad 0<\varepsilon\le\varepsilon_0.
\quad}
\tag{4}
\]

The constants depend on the envelope, patch, degree, and the matched likelihood theorem, but not on the mesh or the collision location. An original observation strength included in \(b_{a,i}\) is held fixed throughout. In particular, triple collisions cannot carry a nonvanishing absolute amount of fixed-degree squared tensor mass.

If \(U_a\) is any unchanged source with \(\sup_a\mathbb E|U_a|^4<\infty\), define \(\mathcal T^U_{a,n}\) by inserting \(U_a\) inside the expectation in (3). The same estimate (4) holds for its step kernel, with a constant also depending on the fourth-moment bound. This assertion concerns the raw marked covariance-Wick coefficient, not the corrected source-posterior coefficient.

## Uniform coefficient bound from the matched theorem

The dependency used here is the following finite-volume, dimension-independent conclusion of the [matched audit](matched-sobolev-audit.md): for each finite pair of bounds \(\kappa_0,B_0\), native diagonal readouts satisfying

\[
\|K\|\le\kappa_0,\qquad\operatorname{tr}K^3\le B_0
\tag{5}
\]

have a whitened matched likelihood \(h\) with \(\|h\|_{L^q(\gamma)}\le H\), for some common \(q>1\) and \(H<\infty\). The same statement holds after any nonnegative diagonal change of readout amplitude; it does not require translation invariance of those amplitudes. This is an invocation of that theorem, not a new proof of it.

Put \(R=I+K\). The degree-\(n\) Hermite coefficient of \(h\) is

\[
T_n=(R^{-1/2})^{\otimes n}\mathcal T_n.
\tag{6}
\]

Reduce \(q\) to at most two if necessary, and fix \(0<\rho\le\sqrt{q-1}\). Gaussian hypercontractivity gives \(\|P_\rho h\|_2\le H\). Hermite orthogonality therefore yields

\[
\frac{\rho^{2n}}{n!}\|T_n\|_F^2\le H^2,
\qquad
\|\mathcal T_n\|_F^2
\le n!H^2\rho^{-2n}(1+\kappa_0)^n.
\tag{7}
\]

Thus bounded matched \(L^q\) controls the **unwhitened** coefficient at each fixed degree. No dimension-dependent trace bound on \(R\) is used: only \(\|R^{1/2}\|\le\sqrt{1+\kappa_0}\). No bound uniform in degree is claimed or needed here.

For the mark, write \(g=h\mathbb E[U\mid Y]\). The matched \(L^q\) bound and the source fourth moment give a common \(r>1\) with \(\|g\|_{L^r(\gamma)}\le H_U\). Explicitly, for \(1<r<\min(q,2)\), Hölder under the true output law gives

\[
\mathbb E_\gamma|g|^r
=\mathbb E_P[h^{r-1}|\mathbb E(U\mid Y)|^r]
\le (\mathbb E|U|^4)^{r/4}
\left(\mathbb E_\gamma
h^{\,1+4(r-1)/(4-r)}\right)^{(4-r)/4},
\tag{8}
\]

which is bounded by choosing \(r\) sufficiently close to one. Its Hermite coefficient is \((R^{-1/2})^{\otimes n}\mathcal T_n^U\), so the same hypercontractive argument proves a uniform fixed-degree bound for the marked unwhitened coefficient. The source is not rescaled when the observation amplitudes change.

## Pair-diagonal theorem

Under (1)–(2) and the matched theorem just stated, for every fixed \(N\ge2\),

\[
\boxed{\quad
\lim_{\varepsilon\downarrow0}\ \sup_{0<a\le a_0}
\int_{\{|z_1-z_2|\le\varepsilon\}}
|t_{a,N}(z_1,\ldots,z_N)|^2\,dz_1\cdots dz_N=0.
\quad}
\tag{P1}
\]

The same statement holds for any chosen pair of label positions, by symmetry. It includes all repeated-site cells. The proof below needs the native posterior and the output log-Sobolev bound, in addition to the matched \(L^q\) theorem. It is stronger than the separate triple-collision estimate for unmarked tensors.

### Native score and covariance deficit

Suppress the mesh index. Let \(Y=X+Z\), \(P=\mathcal L(Y)\), \(Q=N(0,R)\), and \(R=I+K\). In this section \(h(y)=dP/dQ(y)\), and its whitened version is \(\widehat h(z)=h(R^{1/2}z)\). Define

\[
m(y)=\mathbb E[X\mid Y=y],\qquad
D(y)=\operatorname{Cov}(X\mid Y=y),\qquad
M=\mathbb E_P mm^{\mathsf T},\qquad F=K-D.
\tag{P2}
\]

The actual diagonal observation only inserts signed site fields into the original ferromagnet. Association and DSS give \(0\le D_{ij}\le K_{ij}\), hence \(0\le F_{ij}\le K_{ij}\). The native filtering identity used in the matched audit gives \(M\le K^2\) entrywise, and total covariance gives \(\mathbb E_P F=M\). Consequently

\[
\mathbb E_P F_{ij}^2\le K_{ij}M_{ij}
\le K_{ij}(K^2)_{ij}.
\tag{P3}
\]

All inequalities in this paragraph with matrix subscripts are entrywise. In particular no assertion \(D\preceq K\) is made. Nevertheless \(D\succeq0\) and entrywise comparison with the nonnegative \(K\) imply \(\|D\|\le\|K\|=\kappa\), by testing against the coordinatewise absolute value of a vector.

The physical-coordinate relative score and its derivative are

\[
s(y)=\nabla_y\log h(y)=m(y)-KR^{-1}y,
\qquad
\nabla_y s=D-KR^{-1}=H-F,
\qquad H=K^2R^{-1}.
\tag{P4}
\]

The exact score second moment is

\[
\mathbb E_P ss^{\mathsf T}=M-K^2R^{-1}\succeq0.
\tag{P5}
\]

For example, (P5) follows by expanding the square using
\(\mathbb E[mY^{\mathsf T}]=K\) and \(\mathbb E YY^{\mathsf T}=R\); its positivity also expresses the nonlinear gain over the linear predictor. Its diagonal, (P3), and functional calculus give

\[
\mathbb E_P s_i^2
\le (K^3R^{-1})_{ii}\le(K^3)_{ii},
\tag{P6}
\]
\[
\mathbb E_P\|\nabla_y s_i\|^2
\le2(K^3)_{ii}+2(H^2)_{ii}
\le2(1+\kappa)(K^3)_{ii}.
\tag{P7}
\]

Here \(H^2=K^4R^{-2}\preceq\kappa K^3\). These Loewner comparisons involve commuting functions of \(K\), so they are distinct from the entrywise posterior bound.

### Spatial covariance estimate

Use a superscript \({\rm ker}\) for the step kernel of a matrix. The power envelope implies, uniformly in the mesh,

\[
k^{(2)}(z,w)\le C(|z-w|+a)^{2-2p},
\qquad k^{(3)}(z,z)\le C.
\tag{P8}
\]

The convolution and triangle-integral proofs are given below in the verification of (12)–(13). In particular, \((K^3)_{ii}\le Ca^2\). Passing (P3) to step kernels introduces no factor of \(a\): every matrix kernel has value \(a^{-2}\) times its entry, and the kernel of the matrix product is the corresponding integral convolution. Thus

\[
\mathbb E_P\int_{|z-w|\le\varepsilon}
|F^{\rm ker}(z,w)|^2\,dz\,dw
\le C\varepsilon^{4-3p},
\qquad
\mathbb E_P\|F\|_F^2\le\operatorname{tr}K^3\le C.
\tag{P9}
\]

For the deterministic \(H\), write

\[
H=K^2-L,\qquad L=K^3R^{-1}\succeq0,\qquad L\preceq K^3.
\]

Cauchy–Schwarz for the positive matrix \(L\) gives
\(|L_{ij}|\le\sqrt{(K^3)_{ii}(K^3)_{jj}}\le Ca^2\). Therefore

\[
|H^{\rm ker}(z,w)|
\le C\big((|z-w|+a)^{2-2p}+1\big).
\tag{P10}
\]

It follows that \(\|H\|_F\) is uniformly bounded and
\(\|\mathbf1_{\{|z-w|\le\varepsilon\}}H^{\rm ker}\|_2\to0\) uniformly in \(a\), since \(p<3/2\). This argument does not use an invalid entrywise comparison \(H\le K^2\).

### Score entropy and its outer product

Embed the score as the step function
\[
\mathsf s(z,y)=a^{-1}s_i(y),\qquad z\in Q_{a,i},
\]
zero extended outside \(D_a\). Its spatial norm is exactly the coordinate norm \(\|\mathsf s\|_2=|s|\). Equations (P6)–(P8) imply

\[
\mathbb E_P|\mathsf s(z,Y)|^2\le C,\qquad
\mathbb E_P|\nabla_y\mathsf s(z,Y)|^2\le C
\tag{P11}
\]

for every occupied cell. The inherited output log-Sobolev inequality has a dimension-independent constant at most \(e^\kappa\). Apply it to each \(s_i/a\). Using the bounded mean square in (P11) and the lower bound \(x\log x\ge-e^{-1}\) gives

\[
\mathbb E_P\int_D
|\mathsf s(z,Y)|^2\log^+|\mathsf s(z,Y)|^2\,dz\le C.
\tag{P12}
\]

Thus the spatial amplitude tail
\[
\sup_a\mathbb E_P\int_D
|\mathsf s|^2\mathbf1_{\{|\mathsf s|>A\}}\,dz
\longrightarrow0\quad(A\to\infty)
\tag{P13}
\]
is uniformly small. This entropy input excludes the moving-spike possibility that a mere pointwise second-moment bound would leave open.

Let
\[
J_\varepsilon(Y)=
\left(\int_{|z-w|\le\varepsilon}
|\mathsf s(z,Y)\mathsf s(w,Y)|^2\,dz\,dw\right)^{1/2}.
\]
For the region on which both amplitudes are at most \(A\), the displayed integral is at most \(C A^4\varepsilon^2\). The rest is at most twice the product of the total square norm and its amplitude-tail square norm. Consequently

\[
\mathbb E_P J_\varepsilon
\le C A^2\varepsilon+
\sqrt{2}\,
\big(\mathbb E_P\|\mathsf s\|_2^2\big)^{1/2}
\left(\mathbb E_P
\|\mathsf s\mathbf1_{\{|\mathsf s|>A\}}\|_2^2\right)^{1/2}.
\tag{P14}
\]

Since \(\mathbb E_P|s|^2\le\operatorname{tr}K^3\le C\), first taking \(\varepsilon\downarrow0\) and then \(A\to\infty\) proves uniform \(L^1(P)\) smallness of \(J_\varepsilon\).

To upgrade this to \(L^2(P)\), note that
\[
\|\nabla_y s\|\le\|D\|+\|KR^{-1}\|\le2\kappa.
\]
Hence \(y\mapsto|s(y)|\) is \(2\kappa\)-Lipschitz. The same output log-Sobolev inequality, through the usual Herbst argument, gives Gaussian concentration of \(|s|-\mathbb E_P|s|\). Its mean is uniformly bounded by (P6), so
\[
\sup_a\mathbb E_P|s|^r<\infty
\quad\hbox{for every fixed finite }r.
\tag{P15}
\]
Also \(J_\varepsilon\le|s|^2\). Interpolating its \(L^1(P)\) smallness with any fixed \(L^r(P)\) bound for \(r>2\) proves
\[
\lim_{\varepsilon\downarrow0}\sup_a
\|J_\varepsilon\|_{L^2(P)}=0.
\tag{P16}
\]

### Hessian transfer to the Gaussian reference

The exact physical-coordinate Hessian is

\[
\nabla_y^2h
=h\big[H-F+s\otimes s\big].
\tag{P17}
\]

Let \(\mathcal A_\varepsilon(y)\) be the step kernel of the bracketed matrix multiplied by \(\mathbf1_{\{|z-w|\le\varepsilon\}}\), viewed as an element of the spatial Hilbert space \(L^2(D^2)\). Equations (P9), (P10), and (P16) show

\[
\lim_{\varepsilon\downarrow0}\sup_a
\|\mathcal A_\varepsilon\|_{L^2(P;L^2(D^2))}=0.
\tag{P18}
\]

The same bracket without a cutoff has a uniformly bounded \(L^2(P;L^2(D^2))\) norm. Suppose the matched theorem gives \(\|\widehat h\|_{L^q(\gamma)}\le H_0\), \(q>1\). Choose
\[
1<r<\frac{2q}{q+1}.
\]
Hölder under \(P\), with conjugate exponents \(2/r\) and \(2/(2-r)\), gives

\[
\begin{split}
\mathbb E_Q\|h\mathcal A_\varepsilon\|_2^r
&=\mathbb E_P
h^{r-1}\|\mathcal A_\varepsilon\|_2^r\\
&\le
\big(\mathbb E_P\|\mathcal A_\varepsilon\|_2^2\big)^{r/2}
\left(\mathbb E_Q h^{\,r/(2-r)}\right)^{(2-r)/2}.
\end{split}
\tag{P19}
\]

The last factor is bounded because \(r/(2-r)<q\). Thus the pair-localized physical Hessian, evaluated at \(y=R^{1/2}z\), tends uniformly to zero in \(L^r(\gamma;L^2(D^2))\).

### Coefficient extraction and physical-index recovery

Let \(N\ge2\) and \(k=N-2\). The degree-\(k\) Gaussian Hermite coefficient of \((\nabla_y^2h)(R^{1/2}z)\), with its two derivative indices left free, is

\[
B_N=(R^{-1})^{\otimes2}
\otimes(R^{-1/2})^{\otimes(N-2)}\,\mathcal T_N.
\tag{P20}
\]

Indeed, the likelihood coefficient first contributes \(R^{-1/2}\) in every index, as in (6); each physical \(y\)-derivative contributes one further \(R^{-1/2}\) in its derivative index. Thus the localized indices in (P20) are not yet the unwhitened physical tensor indices.

For completeness, Hilbert-valued hypercontractivity follows from
\(\|P_\rho \Psi\|\le P_\rho\|\Psi\|\) and scalar hypercontractivity. Choose a fixed \(0<\rho\le\sqrt{r-1}\). Applying it to the localized Hessian and then using Hermite orthogonality gives

\[
\frac{\rho^{2k}}{k!}
\|\mathbf1_{\{|z_1-z_2|\le\varepsilon\}}B_N\|_F^2
\le
\|P_\rho(\mathbf1_{\{|z_1-z_2|\le\varepsilon\}}\nabla_y^2h)\|_{L^2(\gamma;L^2(D^2))}^2
\longrightarrow0
\tag{P21}
\]

uniformly in the mesh. In (P21), the first two coordinate indices are embedded in \(L^2(D^2)\), the remaining indices retain their Euclidean Hilbert norm, and \(P_\rho\) acts only on the Gaussian output variable. Thus the physical pair cutoff commutes with the Gaussian smoothing and with coefficient extraction.

Undo the remaining \(N-2\) whitening factors first. Their operator norms are bounded by \((1+\kappa)^{1/2}\), and they commute with the first-pair cutoff. This proves the same localized smallness for
\[
C_N=(R^{-1})^{\otimes2}\otimes I^{\otimes(N-2)}\,\mathcal T_N.
\]
Its global Hilbert norm is uniformly bounded by (7).

It remains to recover the first two indices:
\[
\mathcal T_N=(I+K)_1(I+K)_2 C_N.
\tag{P22}
\]
Every correction term has a \(K\) in at least one of those two slots. The envelope (2), extended to a fixed ball, gives a uniform map \(K:L^2(D)\to L^4(D)\) by Young's inequality, because \(|z|^{-p}\) is locally in \(L^{4/3}(\mathbb R^2)\) when \(p<3/2\). For any tensor \(A\), Hölder on the ball \(|z_1-z_2|\le\varepsilon\), followed by integration over the other variables, gives

\[
\|\mathbf1_{\{|z_1-z_2|\le\varepsilon\}}K_1A\|_2^2
\le C\varepsilon\|A\|_2^2.
\tag{P23}
\]

The same holds with \(K_2\), and for \(K_1K_2\) one also uses \(\|K\|\le\kappa\). Equations (P21)–(P23) prove (P1). No spatial regularity of a projected posterior, covariance-operator convergence, or pointwise cycle-cover bound is used.

## Gaussian moment consequence

For the natural plane readout \(X_{a,i}=\sqrt\alpha\,c\,a^{1-\Delta}\sigma_i\), put \(p=2\Delta\). Its unwhitened tensor step kernel is \(\alpha^{N/2}\) times the covariance-Wick kernel of the normalized field \(c\,a^{-\Delta}\sigma_i\).

Assume additionally that, on a smooth nonnegative plane envelope which is at least one on \(D\), the normalized spin smear has moments converging to those of the centered Gaussian with its limiting covariance. This is supplied by the hypothetical joint Gaussian bulk/trace branch in [matched-tensor-control.md](matched-tensor-control.md); it is an additional hypothesis here, not a consequence of (2).

Let \(S_{a,2m}\) be the normalized spin moment kernel and \(W_{a,2m}\) the Gaussian Wick pairing sum formed from its exact two-point kernel. The native Gaussian moment inequality gives
\[
0\le S_{a,2m}\le W_{a,2m}.
\tag{G1}
\]
The envelope moment convergence and covariance convergence imply
\[
\|W_{a,2m}-S_{a,2m}\|_{L^1(D^{2m})}\longrightarrow0
\quad\hbox{for every fixed }m.
\tag{G2}
\]
Indeed, the nonnegative envelope dominates the integral over \(D^{2m}\), and its weighted integral is the difference between a Gaussian Wick moment and the corresponding spin moment. Their limits agree. Repeated-site cells are part of both integrals.

Expand the covariance-Wick coefficient as a finite sum over partial matchings:
\[
\mathcal W_{a,N}(z_1,\ldots,z_N)
=\sum_M(-1)^{|M|}
\left(\prod_{\{i,j\}\in M}k_a^{\rm field}(z_i,z_j)\right)
S_{a,N-2|M|}(z_{\rm unmatched}).
\tag{G3}
\]
Replacing every \(S\) by its Gaussian Wick sum makes (G3) zero for \(N>0\). Each matching factor uses variables disjoint from those in its remaining moment. Since the integral of the two-point envelope over \(D^2\) is bounded, (G2) and Fubini therefore yield
\[
\|\mathcal W_{a,N}\|_{L^1(D^N)}\longrightarrow0
\quad(N\ge3\hbox{ fixed}).
\tag{G4}
\]
Odd degrees vanish identically, and degree two is zero by construction.

Away from the union of all pair diagonals of width \(\varepsilon\), the raw moment bound and the finite expansion (G3) give a uniform pointwise bound depending only on \(N,\varepsilon\). Thus (G4) makes the squared tensor integral there tend to zero. On the union of pair diagonals, sum (P1) over the finitely many pairs. Sending the mesh to zero and then \(\varepsilon\) to zero proves
\[
\boxed{\quad
\|\mathcal T_{a,N}\|_F=\|t_{a,N}\|_{L^2(D^N)}
\longrightarrow0
\quad\hbox{for every fixed }N\ge3.
\quad}
\tag{G5}
\]

Whitening contracts these tensor norms, so (G5) supplies the unmarked all-fixed-degree hypothesis of the matched likelihood/OU bridge in [matched-reference.md](matched-reference.md). That existing bridge then gives matched likelihood convergence. The proof here has no isolated-degree cutoff and does not require constants controlled uniformly in \(N\).

## Auxiliary local amplitude change

Fix a square \(Q\) of side comparable to \(\varepsilon\ge a\), enlarged to a union of lattice cells if needed. Let \(P_Q\) be the diagonal projection on those coordinates, and set

\[
\lambda=\varepsilon^{-(2-p)},\qquad
w=I+\lambda P_Q,\qquad
X^{(w)}=w^{1/2}X,
\qquad K_w=w^{1/2}Kw^{1/2}.
\tag{9}
\]

Here \(w\) is the multiplier for the **squared amplitude**; the amplitude itself changes by \(\sqrt{1+\lambda}\) on \(Q\). This is another native diagonal Gaussian readout of the same Ising law.

The nonzero spectra of \(K_w\) and \(K^{1/2}wK^{1/2}\) agree. The envelope and Schur's test give

\[
\|P_QKP_Q\|\le C\varepsilon^{2-p},
\qquad
\|K_w\|\le\|K\|+\lambda\|P_QKP_Q\|\le C.
\tag{10}
\]

It is necessary to control the mixed cubic terms, not just the cube restricted to \(Q\). Cyclicity of the trace gives the exact expansion

\[
\begin{split}
\operatorname{tr}K_w^3
={}&\operatorname{tr}K^3
+3\lambda\operatorname{tr}(P_QK^3)
+3\lambda^2\operatorname{tr}(P_QKP_QK^2)\\
&+\lambda^3\operatorname{tr}(P_QKP_QKP_QK).
\end{split}
\tag{11}
\]

The following bounds are uniform in \(a\le\varepsilon\):

\[
\operatorname{tr}K^3\le C,\qquad
\operatorname{tr}(P_QK^3)\le C\varepsilon^2,
\tag{12}
\]
\[
\operatorname{tr}(P_QKP_QK^2)\le C\varepsilon^{6-3p},
\qquad
\operatorname{tr}(P_QKP_QKP_QK)\le C\varepsilon^{6-3p}.
\tag{13}
\]

To check (12), truncate \(C|z|^{-p}\) to a fixed ball containing \(D-D\), calling the resulting function \(g\). The diagonal kernel of \(K^3\) is bounded by \(\int g(u)g(v-u)g(v)\,du\,dv\le\|g\|_{3/2}^3<\infty\). Integrating its first coordinate over \(D\) or \(Q\) proves the two assertions.

For the first bound in (13), the two-dimensional convolution estimate for \(1<p<2\) gives

\[
k_a^{(2)}(z,w)\le C(|z-w|+a)^{2-2p}.
\]

Indeed, split the convolution into the two endpoint balls of radius comparable to \(|z-w|+a\) and their dyadic complement; the latter geometric sum converges because \(p>1\). Hence the trace in question is at most \(C\int_{Q^2}(|z-w|+a)^{2-3p}\,dz\,dw\le C\varepsilon^{6-3p}\). For the second bound, integrate the product of three covariance kernels over \(Q^3\), then rescale \(Q\) to unit side. The rescaled triangle integral is finite precisely in the sufficient range \(3p<4\), and contributes \(\varepsilon^{6-3p}\). Replacing the kernels by their versions without \(a\) only increases these integrals. Every diagonal cell is included.

Substituting (12)–(13) into (11) gives

\[
\operatorname{tr}K_w^3
\le C(1+\varepsilon^p+\varepsilon^{2-p}+1)\le C.
\tag{14}
\]

Thus the uniform coefficient estimate (7), and its marked version, apply with constants independent of \(Q,a,\varepsilon\).

## Tensor localization

Covariance-Wick ordering commutes with deterministic linear transformations. In particular,

\[
\mathcal T_n(X^{(w)})=(w^{1/2})^{\otimes n}\mathcal T_n(X),
\]

and the same identity holds with the unchanged source mark. The fixed-degree bound therefore says

\[
\sum_{i_1,\ldots,i_n}|(\mathcal T_n)_{i_1\cdots i_n}|^2
\prod_{r=1}^n(1+\lambda\mathbf1_{i_r\in Q})\le C_n.
\tag{15}
\]

For any three specified label positions, restricting their coordinates to \(Q\) and discarding all other restrictions gives squared mass at most

\[
C_n\lambda^{-3}=C_n\varepsilon^{6-3p}.
\tag{16}
\]

A bounded patch has a cover by \(O(\varepsilon^{-2})\) enlarged squares of side \(O(\varepsilon)\) such that every set of diameter at most \(\varepsilon\) lies inside one cover square. For example, use the grid of side \(\varepsilon\) and enlarge each grid square by one neighboring square in each direction. The cell enlargement has only another fixed effect because \(a\le\varepsilon\). Summing (16) over this cover and the \(\binom n3\) choices of label positions proves (4).

## Scope

The later [bulk extension](bulk-hessian-control.md), with [independent review](bulk-hessian-review.md), checks this proof's geometric inputs for three-dimensional records throughout \(1/2<\Delta<1\). Its cubic-diagonal threshold is \(p<2\), and it includes the logarithmic second convolution at \(p=3/2\). This changes the observation geometry; the plane range proved here remains \(p<4/3\).

The auxiliary rescaling proof alone controls triple collisions and leaves separated close pairs. The matched-Hessian argument (P1) closes that pair issue for unmarked tensors without a simultaneous centered-energy inequality. Neither argument proves the proposed pointwise cycle-cover bound.

The marked statement accompanying (4) remains a triple-collision assertion. A source posterior conclusion requires a separate marked argument or a native enlarged experiment; it is not inferred from that marked triple estimate. The Gaussian moment consequence is conditional on the stated Gaussian branch. No Gaussianity, non-Gaussianity, microscopic boundary saturation, or original critical-limit theorem is established merely by the covariance envelope.

## Review status

The matched \(L^q\) and output log-Sobolev theorems are inherited, independently reviewed inputs. The [all-degree control audit](wick-cycle-review.md) passed the local rescaling, mixed cubic estimates, marked Hölder step, triple localization, complete pair theorem, and Gaussian moment consequence. Its boundary-cell and absolute-mass wording clarifications are incorporated. The separate [physical Hessian audit](wick-hessian-review.md) independently passed the complete pair theorem and Gaussian consequence, including the score entropy step, exact Hermite coefficient and factorial, physical-index recovery, and repeated-label raw Wick argument. The research lead also completed a full read. These reviews do not establish the additional Gaussian hypothesis or microscopic saturation. No commit was made by this route.
