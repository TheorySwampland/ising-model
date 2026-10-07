# A conditional stress-to-four-point non-Gaussian certificate

Status: a proved implication under explicit continuum Hilbert-space and Ward hypotheses, 2026-10-07. None of those continuum hypotheses is established here for the fixed nearest-neighbor critical Ising model. The intended exponent range is \(1/2<\Delta<1\); the comparison of powers below uses only \(\Delta>1/2\).

The result gives a specific positive projection of the connected four-point function, and consequently a real compactly supported smooth test with nonzero fourth cumulant. Its abstract core uses a positive Hilbert norm, one bounded functional, and a directly computed Wick kernel. A finite-norm stress state with a nonzero Ward overlap is a sufficient way to produce the functional. A radial dilation operator, a complete interacting operator-product expansion, and a list of interacting scaling dimensions are not needed for the abstract implication.

## 1. Abstract core and explicit sufficient hypotheses

Let \(\Phi\) be a centered real scalar field in three Euclidean dimensions, with
\[
S_2(x,y)=\langle\Phi(x)\Phi(y)\rangle=|x-y|^{-2\Delta}
\quad (x\ne y),\qquad \Delta>\tfrac12.
\tag{1}
\]
For the final random-field conclusion, assume that its smeared second and fourth moments exist and define continuous symmetric multilinear functionals, and that \(S_4\) has a continuous off-diagonal representative agreeing with those moments on disjoint test supports.

### The minimal Hilbert-space statement

Fix a real degree-two spherical harmonic with the area normalization (5). For \(0<s\le s_0<1\), set
\[
N(s)=\int_{S^2\times S^2}Y(n)Y(m)
S_4(n/s,-n/s,sm,-sm)\,d\Omega(n)d\Omega(m).
\]
Suppose there are a positive Hilbert space, vectors \(v_s\) with \(\|v_s\|^2=N(s)\), and a single bounded linear functional \(L\), independent of \(s\), such that
\[
\|L\|\le M,\qquad 0<M<\infty,\qquad |L(v_s)|\ge c_*s^3,
\qquad c_*>0.
\tag{A1}
\]
Then the connected projection defined in (17) obeys
\[
\boxed{\mathcal K_Y(s)\ge\frac{c_*^2}{M^2}s^6
-A_\Delta s^{4\Delta+4}(1-s^2)^{-4\Delta-4},}
\tag{A2}
\]
where \(A_\Delta=64\pi\Delta(2\Delta+1)/15\). In particular it is positive for all sufficiently small \(s\). One explicit sufficient range is
\[
0<s<\min\left\{s_0,
\left(\frac{c_*^2(1-s_0^2)^{4\Delta+4}}
{2M^2A_\Delta}\right)^{1/(4\Delta-2)}\right\}.
\tag{A3}
\]

**Proof.** Boundedness gives \(\|v_s\|^2\ge |L(v_s)|^2/M^2\). The connected projection is \(N(s)-N_{\mathrm G}(s)\); the elementary computation (10)–(13) bounds its explicit Wick part. The strict inequality between the powers follows from \(\Delta>1/2\). This proves (A2)–(A3), and the disjoint-bump and polarization argument in Section 5 gives a real test with nonzero fourth cumulant.

No dilation operator, stress field, radial spectrum, or operator-product expansion appears in this proof. The Hilbert norm representation and the uniformly bounded functional with its nonvanishing response are the missing inputs if this abstract form is applied directly to a lattice limit. They are not consequences of writing the four-point integral alone.

### A sufficient radial stress mechanism

The following additional hypotheses produce the vectors and functional in (A1). They are used for the radial implementation in Sections 2 and 6, rather than required by the abstract statement:

1. There is a positive Hilbert space with unit vacuum \(|0\rangle\), a nonnegative self-adjoint radial generator \(D\), and the scalar radial adjoint
   \[
   \Phi(x)^\dagger=|x|^{-2\Delta}\Phi(x/|x|^2).
   \tag{2}
   \]
   Products at distinct points strictly inside the unit sphere define the relevant finite-norm states, obtainable also by limits of smooth insertions. Their inner products are the reflected Schwinger functions.
2. The vacuum has \(D|0\rangle=0\). On those product states, radial dilation acts by
   \[
   r^D\Phi(x_1)\Phi(x_2)|0\rangle
   =r^{2\Delta}\Phi(rx_1)\Phi(rx_2)|0\rangle,
   \qquad 0<r<1.
   \tag{3}
   \]
   Rotations act unitarily with \(\Phi\) a scalar.
3. For a suitable real spherical harmonic \(Y\) of degree two and some \(0<\rho<1\), the pair state defined below has a nonzero overlap with a normalized spin-two vector \(|t\rangle\) satisfying
   \[
   D|t\rangle=3|t\rangle,\qquad \|t\|=1.
   \tag{4}
   \]
   A correctly normalized local conformal stress tensor with finite positive \(C_T\) supplies this condition through its Ward three-point function, as checked in Section 6. A formal quadratic form with infinite vacuum variance does not supply it.

These hypotheses include radial positivity, operator domains, and a finite-norm stress state. They do not follow merely from a formal covariance formula for separated spin correlations or from lattice reflection positivity without a reconstruction and limit argument.

Use the ordinary area measure \(d\Omega\) on \(S^2\), of total mass \(4\pi\), and normalize
\[
Y\text{ real},\qquad \ell(Y)=2,\qquad
\int_{S^2}Y^2\,d\Omega=1.
\tag{5}
\]
In particular \(\int Y=0\) and \(Y(-n)=Y(n)\). A fixed stress polarization and an arbitrarily chosen harmonic can be orthogonal. Nonzero overlap in hypothesis 3 must be checked, or the matching harmonic in Section 6 must be chosen.

## 2. Radial pair states and the stress lower bound

For \(0<s<1\), define
\[
|\psi_s^Y\rangle
=s^{2\Delta}\int_{S^2}Y(n)\,
\Phi(sn)\Phi(-sn)|0\rangle\,d\Omega(n).
\tag{6}
\]
The angular integral is a Hilbert-space integral under the hypotheses above. Its vacuum component vanishes, since
\(s^{2\Delta}\langle\Phi(sn)\Phi(-sn)\rangle=2^{-2\Delta}\)
is independent of \(n\). Rotational covariance places the vector in the spin-two sector. Equation (3) gives exactly
\[
|\psi_{\rho r}^Y\rangle=r^D|\psi_\rho^Y\rangle.
\tag{7}
\]

Set
\[
\lambda_\rho=\langle t|\psi_\rho^Y\rangle\ne0.
\]
Self-adjointness of \(D\), (4), and Hilbert-space positivity give
\[
\boxed{\|\psi_{\rho r}^Y\|^2\ge |\lambda_\rho|^2r^6.}
\tag{8}
\]
Indeed the component along \(|t\rangle\) is \(r^3\lambda_\rho\). This is just the norm bound for a single orthogonal projection. No completeness or discreteness of the rest of the interacting spectrum is used.

The radial prefactors in (6) are important. Applying (2) to its two bra insertions cancels the factor \(s^{4\Delta}\) from the two states, and therefore
\[
\|\psi_s^Y\|^2
=\int_{S^2\times S^2}Y(n)Y(m)\,
S_4(n/s,-n/s,sm,-sm)\,d\Omega(n)d\Omega(m).
\tag{9}
\]
There is no additional power of \(s\) outside this expression. For each fixed \(s<1\), all four points remain distinct: the inner and outer radii are \(s\) and \(1/s\), and the two points on each radius are antipodal. Thus (9) avoids every contact diagonal.

The point-pair and angular limits can be made precise without multiplying coincident fields. For fixed \(s\), the inner/outer distance is at least \(s^{-1}-s>0\), and each within-pair distance is positive. If radial reflection positivity has already been established for smooth insertions, approximating the two inner insertions by small disjoint bumps gives a Hilbert Cauchy sequence: every inner product converges by off-diagonal continuity of \(S_4\). The same continuity makes its point-pair limit a continuous Hilbert-valued function of \(n\), so its angular Bochner integral exists. This explains one way to verify the point-state hypothesis; it does not establish radial reflection positivity from the lattice.

## 3. Direct computation and bound of the Gaussian comparison

Let \(S_4^{\mathrm W}\) denote the sum of the three products of the two-point function (1). Define its same angular projection by \(N_{\mathrm G}(s)\). This comparison requires only that explicit Wick function at separated points. In the usual generalized free field realization it is also the squared norm of the Gaussian pair state.

The within-pair Wick contraction is
\[
S_2(n/s,-n/s)S_2(sm,-sm)=2^{-4\Delta};
\]
its angular projection vanishes. The two cross contractions give, with \(z=n\cdot m\) and \(p=2\Delta\),
\[
N_{\mathrm G}(s)=s^{4\Delta}\int Y(n)Y(m)
\left[(1-2s^2z+s^4)^{-p}+(1+2s^2z+s^4)^{-p}\right]
\,d\Omega(n)d\Omega(m).
\tag{10}
\]
For the normalization (5), the spherical-harmonic integration identity yields
\[
N_{\mathrm G}(s)=4\pi s^{4\Delta}I_2(s^2),
\quad
I_2(t)=\int_{-1}^1P_2(z)(1-2tz+t^2)^{-p}\,dz,
\quad P_2(z)=\tfrac12(3z^2-1).
\tag{11}
\]
For clarity, the factor \(4\pi\) is \(2\pi\) from the degree-two integral operator eigenvalue, multiplied by two equal contributions from the even Wick kernel. It does not depend on the chosen normalized degree-two harmonic.

Rodrigues' formula and two integrations by parts give the exact identity
\[
\begin{aligned}
I_2(t)
&=\frac18\int_{-1}^1(1-z^2)^2
\frac{d^2}{dz^2}(1-2tz+t^2)^{-p}\,dz\\
&=\frac12p(p+1)t^2\int_{-1}^1
(1-z^2)^2(1-2tz+t^2)^{-p-2}\,dz.
\end{aligned}
\tag{12}
\]
Both boundary terms vanish because \((1-z^2)^2\) and its first derivative vanish at \(z=\pm1\). For \(0<t<1\), the integrand in the last line is nonnegative. Using
\[
1-2tz+t^2\ge(1-t)^2,
\qquad \int_{-1}^1(1-z^2)^2\,dz=\frac{16}{15},
\]
one obtains
\[
0\le N_{\mathrm G}(s)
\le A_\Delta\,s^{4\Delta+4}(1-s^2)^{-4\Delta-4},
\quad
A_\Delta=\frac{32\pi p(p+1)}{15}
=\frac{64\pi\Delta(2\Delta+1)}{15}.
\tag{13}
\]
In particular, for \(0<r<1\),
\[
\boxed{N_{\mathrm G}(\rho r)\le C_{\rho,\Delta}r^{4\Delta+4},\qquad
C_{\rho,\Delta}=
\frac{A_\Delta\rho^{4\Delta+4}}{(1-\rho^2)^{4\Delta+4}}.}
\tag{14}
\]
These constants are elementary and explicit. Equation (12) also gives
\(N_{\mathrm G}(s)\sim A_\Delta s^{4\Delta+4}\)
as \(s\downarrow0\). The angular projection, not an assumption that all disconnected terms vanish individually before projection, is what produces the additional four powers.

## 4. Optional Gaussian interpretation, including descendants

The same exponent has a separate explanation in the positive-energy Fock realization of a scalar generalized free field. Its one-particle space is the scalar conformal module generated from \(|\Phi\rangle\). At translation level \(k\), the radial energy is \(\Delta+k\). Since the \(k\) translation generators transform as vectors and commute, every spin at that level is at most \(k\). Null vectors can remove states but cannot lower either this energy or the number of vector factors required to obtain a given spin.

A product of two centered Gaussian fields acting on the vacuum has only a vacuum component and a two-particle component. The harmonic in (6) removes the first. For a two-particle vector assembled from levels \(k_1,k_2\), the largest possible spin is at most \(k_1+k_2\). Spin two therefore requires \(k_1+k_2\ge2\), and its radial energy is at least
\[
E_{\mathrm G,\ell=2}\ge2\Delta+2.
\tag{15}
\]
This includes spin-two descendants of scalar composites as well as spin-two primaries. It also explains why a lower one-particle descendant cannot contribute to this particular Gaussian pair state. In this explicit Gaussian Hilbert space, the spectral bound gives the slightly sharper comparison
\[
N_{\mathrm G}(\rho r)\le r^{4\Delta+4}N_{\mathrm G}(\rho).
\tag{16}
\]
The quantitative result below already follows from the direct bound (14), so it needs no additional completeness assumption about the Gaussian module, and no interacting spectrum assumption at all. The explicit generalized-free-field double-trace formulas in [FKPS, §2.1, Eqs. (6)–(7)] provide a primary-source comparison, rather than an input about the Ising operator spectrum.

## 5. A strictly positive connected four-point projection

Define the connected function at distinct points by
\[
S_4^{\mathrm c}=S_4-S_4^{\mathrm W},
\]
and the projected connected quantity
\[
\mathcal K_Y(s)=\int_{S^2\times S^2}Y(n)Y(m)
S_4^{\mathrm c}(n/s,-n/s,sm,-sm)\,d\Omega(n)d\Omega(m).
\tag{17}
\]
The common two-point normalization (1) and (9)–(10) give
\[
\mathcal K_Y(s)=\|\psi_s^Y\|^2-N_{\mathrm G}(s).
\]
Combining (8) and (14) proves the conditional certificate
\[
\boxed{\mathcal K_Y(\rho r)
\ge |\lambda_\rho|^2r^6-C_{\rho,\Delta}r^{4\Delta+4}.}
\tag{18}
\]
Since \(4\Delta+4>6\), for example any
\[
0<r<\min\left\{1,
\left(\frac{|\lambda_\rho|^2}{2C_{\rho,\Delta}}\right)^{1/(4\Delta-2)}
\right\}
\tag{19}
\]
gives
\[
\mathcal K_Y(\rho r)\ge\tfrac12|\lambda_\rho|^2r^6>0.
\tag{20}
\]

This is a nonzero connected four-point witness, not merely a contradiction formulated under a blanket Gaussian assumption. At the free scalar endpoint \(\Delta=1/2\), the powers coincide and this argument gives no strictly positive difference, consistently with the ordinary free scalar stress tensor.

The weights \(Y(n)Y(m)\) change sign. Thus the positive projection in (20) by itself does not assert a positive value of the connected function at every configuration, nor conflict with a separately available pointwise sign inequality for a ferromagnetic Ising connected correlation.

To reach the original random-field form of non-Gaussianity, (20) and continuity off the diagonals imply that \(S_4^{\mathrm c}\) is nonzero at some distinct quadruple. Choose four real smooth nonnegative bumps supported in sufficiently small disjoint neighborhoods of those four points. Their connected multilinear moment
\(K(f_1,f_2,f_3,f_4)\)
is nonzero. For the associated symmetric real four-linear form, polarization gives
\[
K(f_1,f_2,f_3,f_4)=\frac{1}{2^4\,4!}
\sum_{\epsilon\in\{-1,1\}^4}
\left(\prod_{j=1}^4\epsilon_j\right)
K\left(\sum_j\epsilon_jf_j,\sum_j\epsilon_jf_j,
\sum_j\epsilon_jf_j,\sum_j\epsilon_jf_j\right).
\tag{21}
\]
Consequently at least one real \(f\in C_c^\infty(\mathbb R^3)\subset\mathcal S(\mathbb R^3)\) satisfies
\[
\kappa_4(\Phi(f))=
\mathbb E[\Phi(f)^4]-3\mathbb E[\Phi(f)^2]^2\ne0.
\tag{22}
\]
This proves non-Gaussianity under the stated hypotheses. The use of disjoint bumps first makes this deduction insensitive to contact terms in the extension of \(S_4^{\mathrm c}\).

## 6. How a normalized finite-norm stress supplies the overlap

This section is a check of the additional continuum input, not its construction from lattice couplings. Assume a local symmetric traceless conformal stress tensor \(T_{ij}\) of dimension three in the same radial Hilbert space, normalized to generate the scalar translation/dilation Ward identities. Use
\[
\langle T_{ij}(x)T_{kl}(0)\rangle
=C_T|x|^{-6}\mathcal I_{ij,kl}(x),\qquad 0<C_T<\infty,
\tag{23}
\]
where \(I_{ij}(x)=\delta_{ij}-2x_ix_j/|x|^2\) and
\[
\mathcal I_{ij,kl}=\tfrac12(I_{ik}I_{jl}+I_{il}I_{jk})
-\tfrac13\delta_{ij}\delta_{kl}.
\]
The finiteness and state interpretation of (23) are essential.

In the Euclidean stress convention of [OP], the scalar three-point tensor structure and its Ward normalization give
\[
\langle T_{ij}(z)\Phi(x)\Phi(y)\rangle
=\frac{a_T}{|z-x|^3|z-y|^3|x-y|^{2\Delta-3}}
\left(\widehat V_i\widehat V_j-\frac{\delta_{ij}}3\right),
\quad
V=\frac{z-x}{|z-x|^2}-\frac{z-y}{|z-y|^2},
\tag{24}
\]
\[
a_T=-\frac{3\Delta}{8\pi}\ne0.
\tag{25}
\]
Equations (24)–(25) are the \(d=3\), scalar two-point coefficient one specialization of [OP, Eqs. (3.1), (3.2), and (6.20)]. The overall sign changes if the stress convention is reversed; the squared bound (18) does not. Ward contact normalization fixes this coefficient: an arbitrarily normalized separated-point tensor candidate is insufficient.

Choose a real symmetric traceless polarization \(e\) with \(e_{ij}e_{ij}=1\), and let
\[
Y_e(n)=\frac{e_{ij}n_in_j}{\sqrt{8\pi/15}}.
\tag{26}
\]
The elementary sphere integral
\[
\int n_in_jn_kn_l\,d\Omega
=\frac{4\pi}{15}\left(\delta_{ij}\delta_{kl}
+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}\right)
\]
shows that (26) has norm one.

Let \(|T(e)\rangle\) denote the radial state of \(e_{ij}T_{ij}(0)\), with the standard tensor inversion in its bra. Equation (23) gives \(\|T(e)\|^2=C_T\). Take \(|t\rangle=|T(e)\rangle/\sqrt{C_T}\). Sending the stress insertion in (24) to infinity, including its radial tensor inversion, gives
\[
\langle T(e)|\Phi(\rho n)\Phi(-\rho n)|0\rangle
=a_T(2\rho)^{3-2\Delta}e_{ij}n_in_j.
\tag{27}
\]
Indeed the inversion matrices remove the reflected direction in \(\widehat V\), leaving the direction \(n\). Multiplication by the prefactor in (6) and angular integration yield the explicit nonzero overlap
\[
\boxed{\lambda_\rho
=\frac{a_T\,2^{3-2\Delta}}{\sqrt{C_T}}
\sqrt{\frac{8\pi}{15}}\,\rho^3\ne0.}
\tag{28}
\]
Thus finite \(C_T\), the genuine conformal Ward normalization, and a matched spin-two component make (19) a fully specified conditional scale. No numerical value of \(C_T\) or \(\Delta\) is inserted here.

There are two ways to connect this calculation to the abstract statement. The dilation-eigenvector argument of Section 2 takes \(L(v)=\langle t|v\rangle\), \(M=1\), and \(c_*=|\lambda_\rho|/\rho^3\) for \(s<\rho\). Alternatively, once the finite-norm state and the Ward matrix element (27) are available for every small \(s\), (28) gives (A1) directly with
\[
c_*=
\frac{|a_T|\,2^{3-2\Delta}}{\sqrt{C_T}}
\sqrt{\frac{8\pi}{15}}.
\]
This second use needs no separate construction of a self-adjoint dilation generator. It still requires the positive Hilbert norm for the pair insertions and the bounded stress functional; those domain and positivity conditions cannot be replaced by a formal three-point expression.

## 7. Why singular generalized-free-field stress is outside the criterion

Dütsch and Rehren construct a local conserved stress density for generalized free fields as a quadratic form whose vacuum fluctuations are infinite, rather than as a Wightman field with the vacuum in its operator domain [DR, §3, especially Eqs. (3.6)–(3.9)]. Such a form can implement generators without creating a finite-norm vector \(T|0\rangle\). It therefore does not satisfy hypothesis 3 or (23), and the Hilbert projection in (8) is unavailable. This is precisely why the word “finite” cannot be removed from the present criterion.

Conversely, the proof does not require an a priori expansion of the interacting stress into local Wick polynomials. The state may lie in a larger Hilbert space than the cyclic subspace generated by \(\Phi\); its nonzero overlap with the pair state and its definite radial energy are the properties actually used. If a proposed additional sector is orthogonal to every \(\Phi\)-pair, it cannot supply the Ward overlap (28).

## 8. Consequence for the current lattice program and unresolved inputs

The auxiliary construction in [auxiliary-field.md](auxiliary-field.md) and the exact responses in [auxiliary-response.md](auxiliary-response.md) and [auxiliary-ward.md](auxiliary-ward.md) concern the fixed Ising model and preserve its spin marginal. They provide neither the radial Hilbert representation used here nor the finite-norm conformal stress in (23). This note supplies a conditional destination for that work: once a genuine stress limit and its nonzero Ward normalization have been established together with the scalar conformal limit, non-Gaussianity can be obtained from the four-point inequality (18), without a separate numerical bootstrap spectrum input.

The unsolved inputs remain the existence and full uniqueness of the required field limit, its exponent in the target interval, reconstruction and conformal/radial positivity with the stated domains, a finite-norm dimension-three stress, the distributional Ward and contact normalization, and passage of the required moments from the lattice. Positivity and a formal local response alone do not establish any of these limit statements. The exact auxiliary identities are useful because they fix finite-lattice response and contact conventions against which these limits can be tested.

The relevant Hilbert norm must also be distinguished from an ordinary Euclidean random-variable variance. A diverging raw score variance does not by itself rule out a finite reflection-Hilbert limit: centered noise with covariance supported only on coincident points has zero reflected two-point form between strictly separated inner and outer supports, even when its unreflected variance is large. Such noise can be null in the reflection quotient. Conversely, a formal separated-point cancellation does not supply the bounded functional in (A1); its norm and nonzero action must be proved in the actual positive reconstruction.

## Primary sources and use boundaries

**[OP]** H. Osborn and A. Petkou, *Implications of Conformal Invariance in Field Theories for General Dimensions*, arXiv:hep-th/9307010v2, 1993-08-04; *Annals of Physics* **231** (1994), 311–362. The arXiv title page writes the second author as “A. Petkos.” [Version record](https://arxiv.org/abs/hep-th/9307010v2), [PDF](https://arxiv.org/pdf/hep-th/9307010), [DOI](https://doi.org/10.1006/aphy.1994.1045). Used only for the continuum stress/scalar tensor structures and the Ward normalization in Eqs. (2.23), (3.1)–(3.2), and (6.20), verified on printed pp. 7, 10, and 23. It supplies no lattice-limit theorem.

**[FKPS]** A. Liam Fitzpatrick, Jared Kaplan, David Poland, David Simmons-Duffin, *The Analytic Bootstrap and AdS Superhorizon Locality*, arXiv:1212.3616v2, 2013-01-24. [Version record](https://arxiv.org/abs/1212.3616v2), [PDF](https://arxiv.org/pdf/1212.3616). Section 2.1, Eqs. (6)–(7), printed pp. 3–4, is used solely as a comparison for the explicitly Gaussian four-point function and its double-trace dimensions. The direct Gaussian estimate (10)–(14) above is independently derived. No large-spin or bootstrap conclusion from that paper is used as an Ising theorem.

**[DR]** Michael Dütsch and Karl-Henning Rehren, *Generalized free fields and the AdS-CFT correspondence*, arXiv:math-ph/0209035v1, 2002-09-19; *Annales Henri Poincaré* **4** (2003), 613–635. [Version record](https://arxiv.org/abs/math-ph/0209035v1), [PDF](https://arxiv.org/pdf/math-ph/0209035v1), [DOI](https://doi.org/10.1007/s00023-003-0141-9). Used to identify the precise infinite-fluctuation boundary of a stress-based Gaussian exclusion.
