# A common occupation law for every natural-plane covariance kernel

Research date: 2026-10-08 UTC. Unit Ising 3.3.2. Authors: batch71_recovery and root. The branch hpc_author_sanity contributed the true-Green form-domain identification, the positive-source truncation check and regularity check; these are author contributions, not independent review. This is a new companion to the frozen TDC author manuscript. It does not alter TDC or any earlier frozen paper. The canonical links the [complete nonauthor review](review-natural-plane-common-occupation-law.md), which found no required mathematical, normalization, source-attribution or scope correction. Statements above about a pending review describe the author freeze; the completed review and subsequent immutable-object preservation are separate later acts.

Every actual NKO/PFI plane covariance kernel admits a common finite positive occupation-measure law with the full natural-plane resolvent Laplace functional. No vanishing-defect hypothesis is needed for the existence of this auxiliary law. The theorem therefore pays more than separate one-potential exponential mixtures: one probability law works simultaneously for every bounded nonnegative Borel spatial potential. Under the additional original condition that NKO uses to identify an actual Ising occupation limit, uniqueness identifies that conditional limit with this law. Existence alone does not assert that the Ising condition holds.

The construction retains the original positive Gaussian bulk source. Its main added steps are the rigorous inverse-energy Fourier pairing, a continuous nonnegative integrable effective plane source, and the actual finite measure that represents its energy functional. Neither an operator-domain vector \(K^{-1}h\) nor a compressed block covariance is assumed.

## 1. Actual objects and precise conclusion

Fix one of the actual NKO/PFI kernel subsequences on the prescribed SQ scales. Retain
\[
 \begin{gathered}
 w(x)=e^{-|x|^2/2},\quad a(y)=e^{-|y|^2/2},\quad s=\sqrt a,\qquad
 b=\kappa*w,\quad B(y)=b(0,y),\\
 v=\int_{\mathbb R^3}w b,\qquad
 \mu(dy)=\rho_\mu(y)\,dy,\quad \rho_\mu=a/\theta,\\
 K(x,y)=\theta^{-1}s(x)\kappa_P(x-y)s(y),\qquad
 h=\frac{sB}{\sqrt{\theta v}},\qquad d\mathfrak m=h^2dy .
 \end{gathered}
 \tag{OCL1}
\]
Here \(\theta>0\), \(v>0\), \(K\) is compact, positive, injective and has norm one on \(L^2(dy)\). The function \(\kappa_P(y)=\kappa(0,y)\) is nonnegative, continuous off zero, bounded at infinity and bounded by \(C|y|^{-3/2}\) near zero. In particular its two-dimensional singularity is locally integrable. The original source satisfies \(0<B\le1\).

Use the ordinary Fourier transform \(\widehat u(p)=\int e^{-ip\cdot y}u(y)\,dy\). PFI and TDC give
\[
 \begin{gathered}
 \kappa(x)=\int e^{ik\cdot x}F(k)\,dk,\qquad
 m(p)=\int_{\mathbb R}F(q,p)\,dq>0\quad\hbox{a.e.},\\
 W(q,p)=(2\pi)^{3/2}e^{-(q^2+|p|^2)/2},\qquad
 \ell(p)=\int_{\mathbb R}W(q,p)F(q,p)\,dq,\\
 J=\int_{\mathbb R^2}\frac{\ell(p)^2}{m(p)}\,dp,\qquad
 p_0=1-J/v\in(0,1),\qquad
 B(y)=\int e^{ip\cdot y}\ell(p)\,dp .
 \end{gathered}
 \tag{OCL2}
\]
The absolute meaning of the last integral is checked below. TDC proves the actual weighted-plane trace form \((\mathcal E^\mu,D^\mu)\), its Green operator
\[
 G^\mu f(x)=\int\kappa_P(x-y)f(y)\,\mu(dy),\qquad
 U G^\mu U^{-1}=K,\qquad Uf=s f/\sqrt\theta ,
 \tag{OCL3}
\]
and \(A_\mu=(G^\mu)^{-1}\ge I\). It also proves that \(B\in D^\mu\), that \(\mathcal E^\mu(B,z)\ge0\) for all nonnegative \(z\in D^\mu\), and that the transform
\[
 g=B/\sqrt v,\quad
 D^h=\{f\in L^2(\mathfrak m):gf\in D^\mu\},\qquad
 \mathcal E^h(f,z)=\mathcal E^\mu(gf,gz)
 \tag{OCL4}
\]
is Dirichlet. In this notation \(g^2\mu=\mathfrak m\), \(Ug=h\), \(1\in D^h\), and
\(\mathcal E^h(1,1)=J/v=1-p_0\). TDC uses the actual full radial/Stieltjes theorem and positive bulk source; finite geometric symmetry alone is not a substitute for that input.

**Theorem.** For each such actual \(\kappa\), there is a probability law \(\mathbb Q_\kappa\) on finite positive Radon measures \(\eta\) on the physical plane such that, for every bounded nonnegative Borel \(q\),
\[
 \begin{split}
 \mathbb E_{\mathbb Q_\kappa}e^{-\eta(q)}
 &=H_\kappa(q)\\
 &:=1-\left\langle \sqrt q\,h,
       (I+M_{\sqrt q}KM_{\sqrt q})^{-1}\sqrt q\,h
          \right\rangle_{L^2(dy)} .
 \end{split}
 \tag{OCL5}
\]
The same law works for all \(q\). It has
\[
 \mathbb Q_\kappa(\eta=0)=p_0,\qquad
 \mathbb E_{\mathbb Q_\kappa}\eta(dy)=\mathfrak m(dy),\qquad
 \mathbb E_{\mathbb Q_\kappa}\eta(\mathbb R^2)=\|h\|_2^2<\infty .
 \tag{OCL6}
\]
The proof constructs a regular symmetric Hunt process on the physical plane and a finite nonnegative density \(\nu\) of total mass \(1-p_0\). With mass \(p_0\) choose the zero measure; with the remaining subprobability initial measure \(\nu\), take the process's occupation up to its lifetime. Its occupation is finite for \(\nu\)-almost every starting point.

This theorem is unconditional at the actual covariance-kernel level. Its dependence on TDC is explicit; TDC was an actual frozen author object awaiting separate review when this derivation began. There is no assumption here of a Gaussian Ising field, no conclusion of a defect floor, and no assertion of spatial locality of that field.

## 2. The inverse Fourier energy pairing on the true form domain

Write \(G=G^\mu\). Because \(G\) is bounded positive and faithful, its inverse \(A_\mu\) is self-adjoint and
\[
 D^\mu=D(A_\mu^{1/2}),\qquad
 \mathcal E^\mu(Gf,u)=\langle f,u\rangle_\mu,\qquad
 \mathcal E^\mu(Gf,Gf)=\langle f,Gf\rangle_\mu .
 \tag{OCL7}
\]
The space \(D(A_\mu)=\operatorname{Ran}G\) is form-dense. Smooth compact functions are dense in \(L^2(\mu)\), and
\(\mathcal E^\mu(G(f_n-f),G(f_n-f))\le\|G\|\|f_n-f\|_\mu^2\).
Since \(A_\mu\ge I\), energy convergence controls the ordinary form norm. Thus \(G(C_c^\infty)\) is a form core in the density sense; its elements need not have compact support.

For \(f\in C_c^\infty\), set \(\xi_f=\rho_\mu f\in C_c^\infty\). The actual Green identity gives \(u_f=Gf=\kappa_P*\xi_f\) and \(\widehat u_f=(2\pi)^2m\widehat{\xi_f}\). Therefore
\[
 \mathcal E^\mu(u_f,u_{f'})
 =\int m(p)\widehat{\xi_f}(p)
                 \overline{\widehat{\xi_{f'}}(p)}\,dp
 =(2\pi)^{-4}\int
       \frac{\widehat u_f(p)\overline{\widehat u_{f'}(p)}}{m(p)}\,dp .
 \tag{OCL8}
\]
This starts from actual Green potentials. All integrals converge because \(m\) is locally integrable and has at most polynomial growth, while these test transforms are Schwartz.

The extension to the full form domain also identifies the Fourier transform, rather than merely assigning it a symbol. If \(u_n\) in this core converges in form norm to \(u\), then OCL8 makes \(\widehat u_n\) Cauchy in \(L^2(m^{-1}dp)\). For a Schwartz test \(\varphi\),
\[
 \left|\int(\widehat u_n-\widehat u_{n'})\varphi\,dp\right|
 \le
 \|\widehat u_n-\widehat u_{n'}\|_{L^2(m^{-1})}
       \left(\int m|\varphi|^2\,dp\right)^{1/2}.
 \tag{OCL9}
\]
Hence there is a tempered-distribution limit on the Fourier side. On the physical side, \(L^2(\mu)\) convergence implies local \(L^2(dy)\) convergence since \(\rho_\mu\) is bounded below on every compact set. Uniqueness of the distributional limit identifies the two. Polarization now gives, for all \(u,z\in D^\mu\),
\[
 \mathcal E^\mu(u,z)
 =(2\pi)^{-4}\int
       \frac{\widehat u(p)\overline{\widehat z(p)}}{m(p)}\,dp .
 \tag{OCL10}
\]
This conclusion itself supplies a tempered representative for every such \(u\); global ordinary \(L^2(dy)\) was not assumed.

Every \(z\in C_c^\infty(\mathbb R^2)\) lies in \(D^\mu\): extend it to the bulk as \(\chi(x_1)z(y)\), with \(\chi\in C_c^\infty\) and \(\chi(0)=1\). TDC's bulk form contains this smooth compact extension, whose actual trace is \(z\). Since \(B\in D^\mu\) and \(\widehat B=(2\pi)^2\ell\), OCL10 gives
\[
 \mathcal E^\mu(B,z)
 =(2\pi)^{-2}\int
       \frac{\ell(p)}{m(p)}\,\overline{\widehat z(p)}\,dp ,
 \qquad z\in C_c^\infty .
 \tag{OCL11}
\]
In particular this is a legitimate mixed form identity; it does not assert \(B\in D(A_\mu)\).

## 3. A nonnegative integrable effective plane source

TDC's Stieltjes plane formula gives
\[
 0<m(p)\le C\max\{1,|p|^{-1}\}\quad(p\ne0),\qquad
 0\le\ell(p)\le (2\pi)^{3/2}e^{-|p|^2/2}m(p).
 \tag{OCL12}
\]
The latter is immediate from the original Gaussian \(W\). The former uses the actual spectral representative; a null set at \(p=0\) is harmless. Consequently \(\ell\in L^1\), and the last identity of OCL2 is an ordinary absolutely convergent Fourier integral.

Define \(r=\ell/m\) almost everywhere and let
\[
 j(y)=(2\pi)^{-2}\int e^{ip\cdot y}r(p)\,dp .
 \tag{OCL13}
\]
The Gaussian bound on \(r\) makes \(j\) bounded and smooth with bounded derivatives. The symmetries make it real and even. For every real nonnegative \(z\in C_c^\infty\), OCL11 and TDC's source excessivity give \(\int jz\ge0\). Thus \(j\) is a nonnegative distribution and, being continuous, is pointwise nonnegative. Positivity has come from the actual trace of the positive bulk source; a nonnegative Fourier multiplier alone would not have proved it.

Its integrability follows without a guess about the value of a possibly singular fiber at zero. For \(\varepsilon>0\), Fourier Fubini gives
\[
 \int j(y)e^{-\varepsilon^2|y|^2/2}\,dy
 =\int r(p)\frac{e^{-|p|^2/(2\varepsilon^2)}}{2\pi\varepsilon^2}\,dp
 \le\|r\|_\infty .
 \tag{OCL14}
\]
Both sides are initially absolutely convergent since \(j\) is bounded and \(r\) is integrable. As \(\varepsilon\downarrow0\), monotone convergence of the nonnegative left side proves \(j\in L^1\). Thus its ordinary Fourier transform is \(r\) almost everywhere, with the usual continuous version supplied at exceptional points.

Now ordinary absolute Fubini, using \(\ell,j\in L^1\), gives the exact mass pairing
\[
 \int B(y)j(y)\,dy
 =\int \ell(p)\widehat j(-p)\,dp
 =\int\frac{\ell(p)^2}{m(p)}\,dp=J .
 \tag{OCL15}
\]
There is no extra \(2\pi\) factor: the absolute representation of \(B\) in OCL2 uses the Bochner-density convention. This argument does not extend OCL11 to the noncompact function \(B\) without justification.

## 4. The actual potential identity and the full energy measure

We next prove in ordinary functions that
\[
                    \kappa_P*j=B .
 \tag{OCL16}
\]
The convolution on the left is bounded: its near part uses the local integrability of \(\kappa_P\) and boundedness of \(j\), and its far part uses boundedness of \(\kappa_P\) and \(j\in L^1\). It is uniformly continuous. Split the kernel into a compact integrable part and a bounded far part; translations of \(j\) converge uniformly for the former and in \(L^1\) for the latter.

Let \(\gamma_\varepsilon\) be the normalized two-dimensional Gaussian whose Fourier transform is \(e^{-\varepsilon|p|^2}\). By OCL12, \(m(p)e^{-\varepsilon|p|^2}\in L^1\). The spectral representation and absolute Fubini therefore give
\[
 \begin{split}
 (\kappa_P*\gamma_\varepsilon)*j
 &=\int e^{ip\cdot y}m(p)e^{-\varepsilon|p|^2}
                          \widehat j(p)\,dp\\
 &=\int e^{ip\cdot y}\ell(p)e^{-\varepsilon|p|^2}\,dp
       \longrightarrow B(y).
 \end{split}
 \tag{OCL17}
\]
The last convergence is uniform by \(\ell\in L^1\). Associativity with the physical convolution is justified first by nonnegativity and Tonelli; its boundedness then gives finiteness. That physical side converges uniformly to \(\kappa_P*j\), by the uniform continuity just proved. This proves OCL16 without using a pending energy representation. In particular
\(I(j):=\iint\kappa_P(x-y)j(x)j(y)\,dxdy=J<\infty\).

To extend the source identity to every form-domain test, use positive truncations rather than a formal inverse. Define
\[
 f_n=\min\{j/\rho_\mu,n\}\mathbf1_{\{|y|\le n\}},\qquad
 j_n=\rho_\mu f_n\uparrow j,\qquad
 u_n=G^\mu f_n .
 \tag{OCL18}
\]
Then \(f_n\in L^2(\mu)\), \(u_n\in D(A_\mu)\), and \(u_n=\kappa_P*j_n\uparrow B\). These Green identities hold for the bounded compact measurable \(f_n\) by the actual integral formula and its \(L^2(\mu)\) extension. Since \(B\) is bounded and \(\mu\) finite, \(u_n\to B\) in \(L^2(\mu)\). For \(k\ge n\),
\[
 \mathcal E^\mu(u_k-u_n,u_k-u_n)
 =I(j_k-j_n)\le I(j-j_n)\longrightarrow0 .
 \tag{OCL19}
\]
The last limit follows by dominated convergence in the double integral, dominated by the integrable \(\kappa_P(x-y)j(x)j(y)\). Form closedness now gives \(u_n\to B\) in form norm. This order avoids assuming the energy of \(B-u_n\) before the potential identity and closure have been paid.

For every nonnegative \(z\in D^\mu\), the exact generator identity and monotone convergence yield
\[
 \mathcal E^\mu(B,z)
 =\lim_n\mathcal E^\mu(u_n,z)
 =\lim_n\int j_nz\,dy
 =\int jz\,dy<\infty .
 \tag{OCL20}
\]
All tests are actual \(\mu\)-classes, hence Lebesgue classes, and \(j\,dy\ll\mu\). Signed tests follow by their positive and negative parts, which remain in the Dirichlet domain. We have therefore proved a full measure representation, not merely distributional positivity.

Set
\[
 \nu(dy)=\frac{B(y)j(y)}v\,dy,\qquad
 \nu(\mathbb R^2)=J/v=1-p_0,\qquad
 \mathcal E^h(1,f)=\int f\,d\nu\quad(f\in D^h).
 \tag{OCL21}
\]
For the last equality apply OCL20 to \(Bf\in D^\mu\), first for \(f\ge0\), and use the factor \(1/v\) from OCL4. This is a finite positive Radon measure. Moreover \(\nu\ll\mathfrak m\), because \(a\) and \(B\) are strictly positive. Once the regular realization in Section 5 is established, this absolute continuity shows that it charges no polar set and is smooth. The explicit identity also gives its finite energy bound
\(\int|f|\,d\nu\le(1-p_0)^{1/2}\mathcal E^h(f,f)^{1/2}\).
It is already an actual finite measure representing the functional \(f\mapsto\mathcal E^h(1,f)\). After paying the process and irreducibility conditions below, we also identify it with the usual killing measure. The occupation proof itself uses the displayed full measure identity.

## 5. Regularity, the process and finite occupation

The transform has a regular realization on the physical plane, not just an abstract \(L^2\) realization. First \(B=\kappa*w|_P\) is smooth: every derivative can be placed on the Gaussian, and the local-integrability and far bounds on \(\kappa\) justify differentiation and local domination. Since \(B>0\), \(g=B/\sqrt v\) is smooth and bounded below on each compact set.

For \(f\in C_c^\infty\), the product \(gf\) is smooth compact and lies in \(D^\mu\) by the bulk-extension argument. Hence \(C_c^\infty\subset D^h\), which supplies uniform density in \(C_c\). For any \(f\in D^h\), regularity of \(\mathcal E^\mu\) gives \(\psi_n\in D^\mu\cap C_c\) converging to \(gf\) in form norm. Then \(\psi_n/g\in D^h\cap C_c\), and the unitary multiplication in OCL4 gives convergence to \(f\) in the transformed form norm. Thus \(D^h\cap C_c\) is a form core. We have not claimed, just from its inclusion, that \(C_c^\infty\) is itself an energy core.

The reference measure \(\mathfrak m\) is finite, has positive continuous density and full topological support. The regular Dirichlet-form/Hunt-process correspondence gives an \(\mathfrak m\)-symmetric Hunt process \(Y\) on \(\mathbb R^2\), with lifetime \(\zeta\) and positive generator \(A_h\). The unitary map \(Vf=hf\) satisfies
\[
 V A_h V^{-1}=K^{-1},\qquad A_h\ge I,\qquad
 R_0=A_h^{-1},\qquad
 R_0f(x)=\mathbb E_x\int_0^\zeta f(Y_t)\,dt
 \quad(f\ge0).
 \tag{OCL22}
\]
The stochastic resolvent identity is first obtained at positive resolvent parameter; monotone convergence as that parameter decreases to zero, together with \(A_h\ge I\), identifies this zero-resolvent. Quasi-continuous or almost-everywhere versions cause no initial-measure ambiguity because \(\nu\ll\mathfrak m\).

The form is irreducible, which also pays that hypothesis in the selected Beurling–Deny source below. Indeed TDC's nonzero Stieltjes measure gives
\(F(k)=\int_0^\infty e^{-t|k|^2}L(t)\,dt\), where
\(L(t)=\int e^{-t\lambda}\rho(d\lambda)>0\).
Fourier inversion of the positive Gaussian mixture, first in distributions and then by the continuous representative away from zero, makes \(\kappa(x)>0\) for \(x\ne0\). Equivalently its kernel is the positive integral of
\((\pi/t)^{3/2}e^{-|x|^2/(4t)}L(t)\).
The bound \(L(t)\le C(1+t^{-1})\), which follows from \(\int(1+\lambda)^{-1}\rho(d\lambda)<\infty\), makes this physical integral finite and continuous away from zero, with a polynomial far bound. Pairing the positive mixture with a Gaussian shows local integrability, because the corresponding Gaussian integral of \(F\) is finite. Truncating the \(t\)-integral first then proves equality in tempered distributions by Fourier uniqueness and dominated convergence; nonnegative exchanges use Tonelli. The transformed Green kernel relative to \(\mathfrak m\) is
\(v\kappa_P(x-y)/(B(x)B(y))\), strictly positive off the diagonal. A nontrivial invariant set would require the Green operator to preserve support on that set, contradicting this strict positivity and the full positive reference density.

The selected Beurling–Deny theorem applies to every pair of form-domain functions for an irreducible quasi-regular symmetric form. In its decomposition, putting the first argument equal to \(1\in D^h\) kills both the strongly local term and the jump-difference term. Thus its killing measure \(k\) satisfies
\(\mathcal E^h(1,f)=\int f\,dk\), and \(k(\mathbb R^2)=\mathcal E^h(1,1)<\infty\).
Comparison with OCL21 and uniform density of the regular core in \(C_0\) proves \(k=\nu\). This is an actual measure identification, rather than terminology for an unspecified positive energy dual.

The finite lifetime requirement is now paid, with the exact original weight:
\[
 \int\nu(dx)\,\mathbb E_x\zeta
 =\int R_0 1\,d\nu
 =\mathcal E^h(1,R_0 1)
 =\langle1,1\rangle_{\mathfrak m}
 =\|h\|_2^2<\infty .
 \tag{OCL23}
\]
Here \(1\in L^2(\mathfrak m)\), \(R_0 1\in D(A_h)\), and OCL21 applies. Positivity makes \(\zeta\) finite for \(\nu\)-almost every starting point.

Define a probability by assigning mass \(p_0\) to \(\eta=0\), and by integrating the process law against the subprobability initial measure \(\nu\) on the other branch, with
\[
              \eta(C)=\int_0^\zeta\mathbf1_C(Y_t)\,dt .
 \tag{OCL24}
\]
This is a finite positive Borel measure almost surely by OCL23, and hence a Radon measure on the Polish plane. Joint measurability of the process supplies a measurable random measure, for example through a countable determining family of compact continuous tests. The total probability is \(p_0+\nu(\mathbb R^2)=1\).

## 6. One law for all spatial potentials

Let \(q\ge0\) be bounded Borel, let \(M_q\) denote multiplication, and set
\(R_q=(A_h+M_q)^{-1}\). The bounded-potential Feynman–Kac formula gives
\[
 R_q f(x)=
 \mathbb E_x\int_0^\zeta
     e^{-\int_0^t q(Y_s)\,ds}f(Y_t)\,dt
 \quad(f\ge0).
 \tag{OCL25}
\]
One may first use a positive resolvent parameter. The bounded perturbation follows by the time-ordered Duhamel expansion at each finite time; all absolute terms are bounded by \(e^{t\|q\|_\infty}\). Positivity then permits decreasing the extra parameter to zero. Thus the generator and multiplication conventions in OCL25 are fixed, rather than borrowed from a finite matrix formula.

For paths of finite lifetime, the ordinary fundamental theorem of calculus gives
\(1-e^{-\eta(q)}=\int_0^\zeta q(Y_t)e^{-\int_0^tq(Y_s)\,ds}\,dt\).
Therefore
\[
 \begin{split}
 \mathbb E_{\mathbb Q_\kappa}e^{-\eta(q)}
 &=1-\int R_q q\,d\nu\\
 &=1-\mathcal E^h(1,R_q q)\\
 &=1-\int q(1-R_q q)\,d\mathfrak m .
 \end{split}
 \tag{OCL26}
\]
The last equality is the weak resolvent equation with test \(1\in D^h\). It is valid for this bounded Borel \(q\), since \(\mathfrak m\) is finite. All pairings with \(\nu\) are legitimate by OCL21.

Under the unitary map \(V\), the last subtracted expression in OCL26 equals
\[
 \begin{split}
 \langle h,M_qh\rangle
 -\langle M_qh,(K^{-1}+M_q)^{-1}M_qh\rangle
 =\langle\sqrt q\,h,
       (I+M_{\sqrt q}KM_{\sqrt q})^{-1}\sqrt q\,h\rangle .
 \end{split}
 \tag{OCL27}
\]
The bounded resolvent identity proves this formula even if \(q\) vanishes on a set; no inverse of \(M_q\) is used. The inverse involving \(K^{-1}\) is its self-adjoint form sum, whose inverse is bounded. This proves OCL5 simultaneously for all bounded nonnegative Borel potentials.

For bounded nonnegative \(f\), the same argument at zero potential gives
\[
 \mathbb E_{\mathbb Q_\kappa}\eta(f)
 =\int R_0f\,d\nu
 =\mathcal E^h(1,R_0f)
 =\int f\,d\mathfrak m .
 \tag{OCL28}
\]
Hence the mean measure is precisely \(\mathfrak m\), not a renormalized surrogate.

On the process branch, \(\zeta>0\) for \(\nu\)-almost every starting point. For instance the sub-Markov survival probabilities \(T_t1(x)=\mathbb P_x(\zeta>t)\) increase as \(t\downarrow0\); strong continuity in the finite reference \(L^2(\mathfrak m)\) identifies their limit with one almost everywhere. Since \(\nu\ll\mathfrak m\), the same is true for \(\nu\)-almost every start. Thus the process branch has nonzero occupation mass, and the atom at the zero measure is exactly \(p_0\). This finishes OCL6.

## 7. What this compatibility theorem does and does not decide

For any finite family of bounded nonnegative Borel profiles \(q_1,\ldots,q_n\), OCL5 with \(q=\sum t_iq_i\) is the joint Laplace transform of the actual vector \((\eta(q_i))\) under this single law. In particular it is jointly completely monotone for \(t_i>0\). This statement no longer rests on separate scalar mixtures or on a signed formal effective source.

Laplace functionals on nonnegative compact continuous tests determine a law of finite positive measures, with the constant test fixing total mass when needed. Under the additional same-sequence hypothesis \(\delta_R\to0\), NKO's actual occupation tightness and Laplace identification therefore identify its conditional limiting law with \(\mathbb Q_\kappa\). Without that hypothesis, OCL supplies an auxiliary law for the same actual covariance kernel and makes no assertion that the original lattice occupation converges to it.

The result shows that the continuous plane resolvent's common-law/complete-monotonicity condition, like TDC's Dirichlet condition, is automatically compatible with every actual NKO/PFI covariance kernel. This particular necessary-condition test therefore gives no contradiction by itself. It does not identify the full original current geometry, nonlinear plane posterior, deleted-model absorption, or a Gaussian spatial Markov property. TDC's inverse plane multiplier has a genuine nonlocal jump part; the process here is not asserted to be a local diffusion.

Earlier units already gave source-occupation resolvent identities under explicit Gaussian-candidate assumptions and a Brownian integrated-lifetime interpretation for Coulomb bulk covariance. Those results are substantive prior inputs in the research landscape, not superseded by a unit label. The increment here is the actual full natural-plane kernel, its rigorous positive source density and finite-measure representation, and a common occupation law for that kernel without defect collapse or a pure Coulomb assumption. Standard Fourier, Dirichlet, Hunt, Feynman–Kac and Laplace-uniqueness theorems are not claimed as new.

The original non-Gaussian field limit, uniqueness across the prescribed kernel subsequences and the full real scale mesh, conformal covariance, and the nonlinear CP posterior approximation remain unresolved by this theorem.

## 8. Source and role ledger

| Source | Actual object and use |
| --- | --- |
| TDC author raw | be35788a89b1c01255df3f1301bcb635a748208e; 23,331 B /276 literal LF; SHA-256 94e78dd4e405e9b07be257778126f8ebeb3b9fe9635cadbdb70b62e4adfa5f6e. Frozen 21:15:18 UTC, uniquely saved 21:16:19, whole actual body equal/hash readback 21:16:27. This writer coauthored and fully read the 276-line proof. Its actual trace, inverse form and positive-source excessivity are adopted explicitly; separate nonauthor review/publication are not presumed completed by this writer. |
| NKO author raw | 289a30a9b01987abd15db3f4216cf16065d5cbc7; 34,687 B /373 literal LF; SHA-256 bcb636849fb395d3489efc8fc4e0c82a453946c44a49a322d6b4799a6bb2dfac. Coauthored and fully read previously; whole exact object refetched at 20:44:16 and hash-verified at 20:46:27 during recovery. Used for the actual SQ kernel/operator/source objects and the separately conditional occupation identification. |
| PFI author raw | f6a5303a38dec13fedaa13ddea55e4480bb61629; 22,221 B /215 literal LF; SHA-256 9ef81be00c5bd00cd6bc591504717f6046a3e55473fd98dec53f33a0345e7b46. Full 215-line reading completed 20:19:15; exact object refetched/hash-verified at 20:44:16/20:46:27. Used for faithful actual plane trace and \(0<J/v<1\). Later canonical/publication identities are separately recorded by root. |
| Plain-pro unit source-occupation resolvent | 79563a40dd2a9254b457d831afe2876be95129a6; 18,502 B /266 literal LF; SHA-256 cb2ec075eee99955dbe2db361c53bd60ef6a30432b56942998021af3e1c7783f. Whole actual object fetched/hashed 20:52:57; all lines 1–140 read at 21:20:07 and 141–266 at 21:20:09. Sections 4–5 give the prior conditional common Laplace law and Coulomb bulk bridge interpretation; its specific finite-model hypotheses are not silently adopted as unconditional Ising facts here. This was a source comparison, not a new independent full mathematical review of that paper. |

The classical process existence input was read in the publisher's chapter of Zhen-Qing Chen and Masatoshi Fukushima, [*Symmetric Markov Processes, Time Change, and Boundary Theory*](https://assets.press.princeton.edu/chapters/s9628.pdf), Theorem 1.5.1 and surrounding process definitions (extracted lines 1620–1645). That is the regular-form/Hunt correspondence used after the physical regularity proof above; the entire book and its historical proof are not claimed to have been reread.

The bounded-potential stochastic resolvent was checked in P. J. Fitzsimmons and Jim Pitman, [*Kac's moment formula and the Feynman–Kac formula for additive functionals of a Markov process*](https://www.stat.berkeley.edu/~pitman/kac.pdf), Stochastic Processes and their Applications 79 (1999), 117–134. Actual selected readings covered the measurable-process/Green setup at extracted lines 52–107 and Section 4 formulas (33)–(35) at lines 553–592, with the surrounding generator discussion through 622. The form version and the zero-resolvent passage needed here are specified in Sections 5–6; no finite-state theorem is silently treated as the continuous construction.

TDC's source ledger records the exact base radial/Stieltjes proof and primary trace theorem. Liping Li's [*Generalizing Dirichlet-to-Neumann Operators*, arXiv:2202.10914v1](https://arxiv.org/pdf/2202.10914) was additionally checked at the actual excessive-transform formulas and Corollary 3.13, extracted lines 1521–1637, for the process/resolvent conventions. The physical-plane regularity and explicit \(\nu\) representation needed here are separately proved above.

The killing-measure identification was checked against Zhen-Qing Chen, Masatoshi Fukushima and Jiangang Ying, [*Traces of symmetric Markov processes and their characterizations*, arXiv:math/0606784](https://arxiv.org/pdf/math/0606784), Appendix Theorem A.1(i), equation (A.2), at extracted lines 3910–3934 (printed page 49). The stated irreducibility and quasi-regularity hypotheses are paid in Section 5. Its all-form-domain decomposition and explicit strongly local condition allow the argument \(1\) without a compact-support substitution. The child first located and read this source; this writer independently opened the actual primary PDF and read the complete displayed statement and conditions before adopting it. No full 53-page review is claimed.

The author roles remain explicit: batch71_recovery and root supplied the full construction; root contributed the finite-lifetime weak-form calculation and the absolute Fourier mass pairing; hpc_author_sanity supplied the true-Green domain bridge, checked the truncation order and checked regularity. None of those participants supplies an independent review of this manuscript. The earlier lost trace draft is not an input. All other unit files were used read-only. This final paragraph preserves the author roles and scope of the frozen draft. The separate author-freeze record is 2026-10-08 21:27:29 UTC; that timestamp was recorded as metadata and was not present in this raw paragraph. The exact raw was subsequently saved as 5a6d5ab4799077aef44ad071437b94d3552d6642 and fully read back at 2026-10-08 21:28:56 UTC. Its separately actual complete raw-review prefix is 28166325c39ad324d1e226f002f87a6b852a5be9, 34565 B /225 literal LF, SHA-256 fa623e70711af1cf9659c9c2ce487cd4f11ee95138557f8806ab3bdab39cad78, read back at 2026-10-08 21:54:27 UTC. Canonical binding and repository path/tree/commit/ref publication are distinct later operations. No later theorem is inserted as a premise of the frozen proof.
