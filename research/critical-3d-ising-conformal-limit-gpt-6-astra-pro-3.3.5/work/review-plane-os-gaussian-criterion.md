# Independent review of the plane-OS four-point criterion

Date: 2026-10-07. The derivations in Sections 1–5 were completed independently after receiving only the geometry and state definitions, before reading [plane-os-gaussian-criterion.md](plane-os-gaussian-criterion.md). The comparison with the completed manuscript is recorded in Section 6. This is a conditional continuum argument, not a proof of the required Ising scaling limit.

## 1. Geometry and the tensor reflection

Write \(x=(x_0,x_1,x_2)\), let
\[
R=\operatorname{diag}(-1,1,1),\quad \theta x=Rx,
\quad y=(L,0,0),\quad h=2L,
\quad 0<\varepsilon\le L/2=h/4.
\]
Let \(Q\ne0\) be real symmetric and traceless, with \(Q_{00}=Q_{0a}=0\). Define
\[
q^2=Q:Q,\qquad Y_Q(n)=n^TQn,
\qquad k=\frac{8\pi}{15}.
\tag{R1}
\]
With ordinary area measure on \(S^2\),
\[
\int Y_Q=0,\quad \int Y_Q(n)n_i\,d\Omega=0,
\quad \int Y_Q(n)n_in_j\,d\Omega=kQ_{ij},
\quad \int Y_Q^2\,d\Omega=kq^2.
\tag{R2}
\]
The first moment vanishes by parity, and the second identity follows from the elementary fourth moment of a uniform sphere. The chosen polarization has \(RQR=Q\), hence \(Y_Q(Rn)=Y_Q(n)\).

A rank-two polar stress has reflection
\[
\Theta\bigl(Q:T(y)\bigr)=(RQR):T(\theta y),
\tag{R3}
\]
with complex conjugation on coefficients in the general complex case. For the conventional stress covariance
\[
\langle T_{ij}(x)T_{kl}(0)\rangle
=C_T|x|^{-6}\mathcal I_{ij,kl}(x),
\quad
\mathcal I_{ij,kl}=\tfrac12(I_{ik}I_{jl}+I_{il}I_{jk})
-\tfrac13\delta_{ij}\delta_{kl},
\]
the vector \(\chi_Q=[Q:T(y)]\) therefore has
\[
\boxed{\|\chi_Q\|_{\mathrm{OS}}^2=C_Th^{-6}q^2.}
\tag{R4}
\]
Indeed \(I(\theta y-y)=R\), so \(\mathcal I(R)Q=RQR\), and the reflected contraction is \((RQR):(RQR)=Q:Q\). This computation actually holds for every symmetric traceless \(Q\) if the reflection factors are retained. Omitting them would give \(Q:(RQR)\), which has the wrong sign for a polarization with only mixed time/space components. The purely spatial choice simplifies the overlap below, rather than licensing omission of the tensor reflection rule.

## 2. Exact stress/pair overlap and a positive lower bound

Use the scalar normalization \(S_2(x,x')=|x-x'|^{-2\Delta}\), \(1/2<\Delta<1\), and set
\[
\psi_\varepsilon
=\varepsilon^{2\Delta}\int_{S^2}Y_Q(n)
[\Phi(y+\varepsilon n)\Phi(y-\varepsilon n)]\,d\Omega(n).
\tag{R5}
\]
The notation denotes plane-reflection Hilbert vectors, defined by the limits described in Section 5. No radial dilation generator is used.

Assume the conventional conformal stress/scalar three-point function, with coefficient \(a_T=-3\Delta/(8\pi)\) in the convention of [Osborn–Petkou, Eqs. (3.1)–(3.2), (6.20)](https://arxiv.org/pdf/hep-th/9307010). For the reflected stress insertion \(z=\theta y\), define
\[
A=h^2+\varepsilon^2,\qquad
D_\pm=A\pm2h\varepsilon n_0,
\qquad P(n)=D_+D_-=A^2-4h^2\varepsilon^2n_0^2.
\tag{R6}
\]
The vector in that tensor structure is, up to an irrelevant overall sign,
\[
V=\frac{z-(y+\varepsilon n)}{D_+}
-\frac{z-(y-\varepsilon n)}{D_-},
\quad
V_a=-\frac{2\varepsilon A n_a}{P}\ (a=1,2),
\quad |V|^2=\frac{4\varepsilon^2}{P}.
\]
The spatial polarization and its zero trace give
\[
Q:\left(\widehat V\widehat V-\frac{I}{3}\right)
=\frac{A^2}{P}Y_Q(n).
\]
Consequently the exact mixed matrix element is
\[
\boxed{
\langle\chi_Q,\psi_\varepsilon\rangle_{\mathrm{OS}}
=a_T2^{3-2\Delta}\varepsilon^3A^2
\int_{S^2}Y_Q(n)^2P(n)^{-5/2}\,d\Omega(n).
}
\tag{R7}
\]
The integral is strictly positive. The signed overlap has the sign of \(a_T\), so the positive lower bound is a bound on its absolute value (or on the overlap after reversing \(\chi_Q\)'s sign).

Since \(P\le A^2\), \(A\le(17/16)h^2\), and \(\|Y_Q\|_2^2=kq^2\),
\[
\boxed{
|\langle\chi_Q,\psi_\varepsilon\rangle|
\ge b_{\Delta,Q,L}\varepsilon^3,
\quad
b_{\Delta,Q,L}=|a_T|2^{3-2\Delta}
\left(\frac{16}{17}\right)^3h^{-6}kq^2>0.
}
\tag{R8}
\]
If the two vectors belong to a common positive Hilbert space, (R4) and Cauchy–Schwarz imply
\[
\|\psi_\varepsilon\|^2
\ge\frac{b_{\Delta,Q,L}^2}{C_Th^{-6}q^2}\varepsilon^6.
\tag{R9}
\]
The qualifier about the common positive Hilbert space is essential. A finite positive two-point coefficient \(C_T\) and a separately reflection-positive scalar family do not by themselves give positivity of their mixed Gram matrix.

## 3. Wick comparison: cancellation and a uniform bound

The within-pair Wick product is constant in both angular variables and disappears under (R2). Write \(\delta=\varepsilon/h\le1/4\). After the change of variables \(u=Rn\), the two cross-pair Wick contractions are equal because \(Y_Q\) is even. Their total projection is exactly
\[
N_{\mathrm G}(\varepsilon)
=2\varepsilon^{4\Delta}h^{-4\Delta}
\int_{S^2\times S^2}Y_Q(u)Y_Q(m)
\left[1+\delta^2q_2(m-u)+\delta^4q_4(m-u)\right]^{-\Delta}
\,d\Omega(u)d\Omega(m),
\tag{R10}
\]
where, for a vector \(v\),
\[
q_2(v)=2v^TRv,
\qquad q_4(v)=|v|^4.
\]
This is an expansion in the smooth separated two-point kernel, not in a rough random field.

To obtain an explicit uniform bound, put \(t=\delta^2\le1/16\) and
\(g_v(t)=(1+q_2(v)t+q_4(v)t^2)^{-\Delta}\).
For \(|v|\le2\),
\[
1+q_2t+q_4t^2\ge(1-t|v|^2)^2\ge\frac9{16},
\quad |q_2+2q_4t|\le10,
\quad 2q_4\le32.
\]
Thus
\[
|g_v''(t)|\le B_\Delta,
\qquad
B_\Delta=100\Delta(\Delta+1)(16/9)^{\Delta+2}
+32\Delta(16/9)^{\Delta+1}.
\tag{R11}
\]
The constant term and the linear term \(-\Delta t q_2(m-u)\) both have zero double angular projection. For the latter, the pieces depending only on \(u\) or only on \(m\) vanish by \(\int Y_Q=0\), and its bilinear part vanishes by the first-moment identity in (R2). Taylor's theorem and (R10) consequently give
\[
\boxed{
|N_{\mathrm G}(\varepsilon)|
\le B_\Delta\|Y_Q\|_1^2
\left(\frac{\varepsilon}{h}\right)^{4\Delta+4}.
}
\tag{R12}
\]
This absolute-value estimate suffices for the connected lower bound. In the positive Gaussian reflection realization the same quantity is nonnegative. No Gaussian Hilbert spectral decomposition is required for (R10)–(R12).

## 4. Independent leading coefficient as a normalization check

The first surviving coefficient can also be evaluated explicitly. From (R2), for the spatial traceless polarization,
\[
\int Y_Q(u)Y_Q(m)q_2(m-u)^2\,d\Omega(u)d\Omega(m)
=16k^2q^2,
\]
\[
\int Y_Q(u)Y_Q(m)q_4(m-u)\,d\Omega(u)d\Omega(m)
=4k^2q^2.
\]
The \(t^2\) term in \(g_v(t)\) is
\(\frac12\Delta(\Delta+1)q_2(v)^2-\Delta q_4(v)\).
It follows that
\[
\boxed{
N_{\mathrm G}(\varepsilon)
=\frac{512\pi^2\Delta(2\Delta+1)}{225}\,q^2
\left(\frac{\varepsilon}{h}\right)^{4\Delta+4}
+O\left((\varepsilon/h)^{4\Delta+6}\right).
}
\tag{R13}
\]
For a harmonic normalized to \(\|Y_Q\|_2=1\), the leading coefficient becomes \(64\pi\Delta(2\Delta+1)/15\). This calculation was performed before reading the main note and is an independent check of its Wick power and normalization; the theorem needs only the uniform bound, not the asymptotic expansion.

## 5. Mixed reflection positivity and the order of point limits

The minimal positivity requirement for (R9) is a positive common Gram form for the stress vector and the angular pair vector, including their mixed entries. Joint Osterwalder–Schrader reflection positivity of the \(\Phi,T\) Schwinger family, for the smooth insertions used here, is a sufficient way to obtain it. Positivity of the scalar subsector and finiteness of the \(TT\) covariance separately do not imply this requirement. Prescribing a three-point function independently can violate the determinant inequality for the resulting two-by-two Gram matrix.

At every fixed \(\varepsilon>0\), choose smooth mollifiers with supports strictly in \(x_0>0\) and with radius much smaller than both \(\varepsilon\) and \(L-\varepsilon\). The pair points have separation \(2\varepsilon\); the reflected and unreflected pair spheres are separated by at least \(2(L-\varepsilon)>0\). The stress/paired-scalar configurations have separation at least \(h-\varepsilon>0\), and the \(TT\) norm uses separation \(h>0\). Hence all second, third, and fourth moment entries of the relevant Gram matrices sample compact sets away from the appropriate diagonals.

Assuming continuity of those off-diagonal Schwinger functions and their agreement with separated smooth insertions, the mollifier inner products converge. Positivity gives Hilbert Cauchy convergence of the vectors. The resulting pair vector depends continuously on its angular variable, so finite angular quadratures converge to its Bochner integral. Subtracting each mollified pair's exact expectation before quadrature is a convenient way to remove a spurious finite-approximation vacuum component; the limiting angular pair is unchanged because its pointwise pair expectation is independent of the direction and \(\int Y_Q=0\).

This constructs the point states first for each fixed \(\varepsilon\), and only then takes \(\varepsilon\downarrow0\) in (R7)–(R12). It does not assume a uniform simultaneous point-mollifier/coincident-pair limit. The lower bound still depends on a finite stress vector in this common reflection Hilbert space, and is not licensed by a formal separated-point tensor formula alone.

No self-adjoint dilation generator, radial state-operator correspondence, or complete OPE is needed in this plane-reflection proof. The explicit conformal form in (R7) is one sufficient way to produce the nonzero overlap; a directly proved uniform bound of the form (R8) would suffice in its place. The exact auxiliary lattice Ward identity does not itself provide either bound.

## 6. Manuscript comparison

The completed manuscript was read in full after the independent derivations above. Its main criterion, explicit constants, tensor reflection, and fixed-separation limit order pass the review. No mathematical correction was required in that version.

In particular, the manuscript's alternative derivative proof of the Wick bound was checked separately. For \(p=2\Delta\), its operator-norm constants are
\[
b_0=1,\quad b_1=p,\quad b_2=p(p+3),\quad
b_3=p(p+2)(p+7),
\quad b_4=p(p+2)(p^2+16p+51).
\]
The fourth derivative of \(|x|^{-p}\) has coefficients
\(p(p+2)(p+4)(p+6)\) for \(n^{\otimes4}\),
\(-p(p+2)(p+4)\) for each of six \(\delta\otimes n\otimes n\) terms,
and \(p(p+2)\) for each of three \(\delta\otimes\delta\) terms. The sum of their absolute coefficient bounds is exactly \(b_4\). Leibniz's formula gives
\[
A_p=2b_4+8b_1b_3+6b_2^2,
\qquad A_2=3144.
\]
The two spherical Taylor remainders contribute a factor \(1/4\), the two Wick contractions contribute a factor two, and \(\|Y_Q\|_1^2\le(32\pi^2/15)q^2\). These reproduce the manuscript's bound
\[
N_{\mathrm G}(\varepsilon)
\le\frac{16\pi^2}{15}A_{2\Delta}q^2
L^{-4\Delta-4}\varepsilon^{4\Delta+4}.
\]
Its estimate and the independent estimate (R12) are both valid; their constants need not coincide.

The manuscript's unnormalized-vector form of the stress three-point function is equivalent to the unit-vector form used above, since
\(X^2=|x_+-x_-|^2/(|z-x_+|^2|z-x_-|^2)\).
Its overlap, lower bound, small-\(\varepsilon\) coefficient, \(TT\) norm, and ratio \(c^2/M^2\) agree with (R7)–(R9). In its notation, \(|a_T|k=\Delta/5\), explaining the apparently different but identical coefficient.

The main text explicitly requires mixed Gram positivity and defines the point-pair states at fixed \(\varepsilon\) through separated smooth OS insertions. Its lattice interface keeps the order: fixed smooth tests and finite packet first, then the mesh limit, then the continuous mollifier limit, and only afterwards the pair-separation limit. These are the correct quantifiers. Any use of that interface must retain the same finite norm bound and a nonzero response constant through the intervening mollifier/packet limits; bounds whose constants deteriorate there would not establish the stated criterion.

The reflection-positive source also has to be a genuine positive-half-space observable, or a limit of such observables with a proved error bound. An exponentially local expression that still extends across the reflection plane does not acquire this property from locality terminology alone. The manuscript conditions its lattice step on a real positive-time candidate, so this is a requirement for implementation rather than a correction to its theorem.

## 7. Independent check of the two-direction simplification

The author proposed a finite-packet variant after the main draft. Its formulas were independently checked before reading their typeset addition. Let \(e_1,e_2\) be orthogonal spatial unit vectors, fix
\(Q=\operatorname{diag}(0,1,-1)\), and set
\[
\psi_\varepsilon^{\mathrm{diff}}
=\varepsilon^{2\Delta}
\left([\Phi(y+\varepsilon e_1)\Phi(y-\varepsilon e_1)]
-[\Phi(y+\varepsilon e_2)\Phi(y-\varepsilon e_2)]\right).
\tag{R14}
\]
The two pair expectations are equal, so the vacuum component cancels. Put \(\delta=\varepsilon/h\), \(u=\delta^2\), and \(f(v)=(1+v)^{-2\Delta}\). Direct contraction gives
\[
\boxed{
N_{\mathrm G}^{\mathrm{diff}}(\varepsilon)
=2\delta^{4\Delta}
\bigl[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\bigr].
}
\tag{R15}
\]
For example, the equal-direction pairing has spatial distance squares \(0\) and \(4\varepsilon^2\); an orthogonal-direction pairing has distance square \(2\varepsilon^2\) in both contractions. This accounts for every factor in (R15).

The bracket is the exact second difference
\[
f(0)+f(4u)-2f(2u)
=\int_0^{2u}\int_0^{2u}f''(s+t)\,ds\,dt.
\]
Since \(0<f''(v)\le2\Delta(2\Delta+1)\) for \(v\ge0\),
\[
\boxed{
0\le N_{\mathrm G}^{\mathrm{diff}}(\varepsilon)
\le16\Delta(2\Delta+1)\delta^{4\Delta+4}.
}
\tag{R16}
\]
This bound is uniform and requires no angular Taylor estimate or angular quadrature.

For the same stress vector \(\chi_Q\), \(Y_Q(e_1)=1\), \(Y_Q(e_2)=-1\), and both directions have \(n_0=0\). The exact mixed response and norm are therefore
\[
\boxed{
\langle\chi_Q,\psi_\varepsilon^{\mathrm{diff}}\rangle
=a_T2^{4-2\Delta}\varepsilon^3h^{-6}(1+u)^{-3},
\qquad \|\chi_Q\|^2=2C_Th^{-6}.
}
\tag{R17}
\]
The associated connected combination satisfies the explicit sufficient bound
\[
\mathcal C_\varepsilon^{\mathrm{diff}}
\ge\frac{a_T^2 2^{7-4\Delta}}{C_T}
\frac{\delta^6}{(1+\delta^2)^6}
-16\Delta(2\Delta+1)\delta^{4\Delta+4}.
\tag{R18}
\]
It is strictly positive for all sufficiently small \(\delta\) if the common mixed OS norm and the assumed stress matrix elements have been constructed. Fixed-\(\varepsilon\) mollifier limits and mixed Gram positivity remain necessary. The angular integral and its approximation disappear, making this variant a simpler interface to finite families of lattice smearings. It does not remove the nonzero response or finite separated-norm hypotheses.

The typeset Section 6.1 was subsequently read and its Eqs. (6.2)–(6.5) checked against (R15)–(R18). In particular, substituting \(a_T=-3\Delta/(8\pi)\) in (R18) gives exactly the manuscript's coefficient \(9\Delta^2 2^{1-4\Delta}/(\pi^2C_T)\). The directions in this exact variant must be orthogonal spatial axes matched to \(Q\); choosing the coordinate vectors \(e_1=(0,1,0)\), \(e_2=(0,0,1)\) makes that condition explicit.

**Final check.** The author incorporated and the reviewer reread both requested clarifications: Section 6 retains the same \(M,c\) after removing mollifier and finite-packet approximations, and Section 6.1 specifies the two coordinate unit vectors explicitly. The main note and this review are frozen for the third research batch, with no unresolved mathematical correction identified by this review. The finite lattice estimates needed to satisfy their conditional premises remain open.
