# The actual SCT kernel as one physical source pairing

Ising 3.3.10, batch 11, 2026-10-09 UTC.  
Author: /root/sct_kernel. Read baseline:
3f4424e14234e47fa5fc8c49252d5959a7e515cd.  
Status: SK1--SK33 and the complete manuscript passed
[nonauthor review](sct-kernel-response-review.md) by
/root/micro_insertion, with no mathematical revision.
The reviewed proof freeze was Git blob
732b7d809cd7c338823ff8a6ba70483578ed749e (908 lines).
The author read back the entire 309-line review, Git blob
a9e1ccd5237dbf4363d9145e4ab6db6285c622be, before this
status-only update. The mathematical body is unchanged.

The previous SR recentering gain can be retained in the **whole
normalized two-field response**, without taking absolute values over
the microscopic external spin pairs. The new device is an elementary
Fourier expansion in the two physical source coordinates. It turns a
smooth source-dependent stress profile into a summable family of
actual stress pairings with two modulated scalar fields. The scalar
field moments of those modulations are bounded independently of their
frequencies by the original positive-bump premise M0.

Combining this expansion with the already proved full-coordinate
OS Dirichlet theorem gives the actual estimate

\[
\left|\mu\!\left[
T_a^0(F_R^\epsilon(\cdot-c))\Phi_a(f)\Phi_a(g)\right]\right|
\le C_{f,g,r_0,M0}|p|\,a^{-1/2}R^{1/2},
\qquad \epsilon\in\{0,a\}.
\tag{SK1}
\]

Here the sources have a common fixed compact support near \(c\),
the shell encloses it, and \(F_R^\epsilon\) is exactly the previous
continuous or corrected SCT strain. The preceding common-profile
OS estimate was \(a^{-1/2}R^{3/2}\). SK1 is a bound for the original
physical response, rather than a coefficient count or a supremum
over individual fused spin pairs. It uses the same arbitrary mesh
set and sufficiently-small-mesh restriction as M0.

More importantly for continuation, every retained source-center
Taylor term, and its complete remainder, now has a paid
corrected-to-continuous comparison. For the odd term of order
\(2k+1\), the physical comparison is
\(C_k|p|a^{3/2}R^{-2k-3/2}\). The remainder after \(N\) odd terms
costs \(C_N|p|a^{3/2}R^{-2N-3/2}\).
These estimates avoid the extra \(a^{-2\Delta}\) loss from an
absolute microscopic source-pair sum. The same Fourier argument
also pays each such term's Wick part separately.

The factor \(a^{-1/2}\) in SK1 is still divergent at every fixed
\(R\). This manuscript does not establish signed SCT vanishing,
a common Ward amplitude, the M0 premise, or the original full
conformal limit. It identifies precisely what the available OS
estimate does pay after preserving the source sum.

## 1. Original object and the premises retained

The state is exactly the infinite-volume critical free NN Ising
state \(\mu\) specified in the problem. Write \(\beta=\beta_c\) and

\[
\Phi_a(f)=b_a\sum_{x\in\mathbb Z^3}\sigma_x f(ax).
\tag{SK2}
\]

The mesh set \(\mathcal A\) may be arbitrary and accumulate at zero;
\(b_a\) is real and nonzero. M0 means one fixed nonnegative,
nonzero smooth bump has a uniform normalized second moment on
this original mesh set. It remains an additional premise. By the
complete moment-transfer theorem M18, restrict to the sufficiently
small original meshes on which every fixed auxiliary bump used
below is controlled. No nearby mesh is introduced.

For convenience denote by \(M\) a resulting plateau-bump second
moment bound. The already proved moment transfer then gives

\[
\|\Phi_a(h)\|_4
\le 3^{1/4}M^{1/2}\mathcal W(h),\qquad
\mathcal W(h)=\sum_{z\in\mathbb Z^3}
 \sup_{x\in z+[0,1)^3}|h(x)|.
\tag{SK3}
\]

This holds for complex \(h\) too. Its proof expands
\(\Phi_a(h)^2\overline{\Phi_a(h)}^{\,2}\), uses nonnegativity and
the finite-current Ising pairing bound, and then sums the positive
envelope \(|h|\). It does not use a false pointwise comparison
between a signed spin sum and the spin sum with absolute weights.

Retain the actual component grids
\(\Gamma_{ii}^a=a\mathbb Z^3\) and
\(\Gamma_{ij}^a=a(\mathbb Z^3+(e_i+e_j)/2)\), \(i<j\), and

\[
\begin{split}
Q^0_{ii}(ax)&=\frac{\beta}{2}
 (1-\sigma_{x-e_i}\sigma_{x+e_i}),\\
Q^0_{ij}(a(x+(e_i+e_j)/2))
 &=\frac{\beta}{2}
 (\sigma_{x+e_i}\sigma_{x+e_j}
       -\sigma_x\sigma_{x+e_i+e_j}),\\
\widetilde Q_{ii}
 &=Q^0_{ii}-\frac13\sum_jQ^0_{jj},\qquad
\widetilde Q_{ij}=Q^0_{ij}\quad(i<j).
\end{split}
\tag{SK4}
\]

For a symmetric, pointwise tracefree profile \(H\),

\[
T_a^0(H)=
\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}
 H_{ij}(u)\widetilde Q_{ij}(u),
\qquad \nu_{ii}=1,\quad \nu_{ij}=2\ (i<j).
\tag{SK5}
\]

There is no extra \(a^3\). All diagonal traces are taken at their
one common vertex; every off-diagonal coefficient remains at its
own plaquette center.

The full actual-coordinate OS estimate DO24 is the second input.
If all spin endpoints of a finite tracefree profile lie strictly
on one side of a legal coordinate site or bond plane, then

\[
\|T_a^0(H)\|_\theta^2\le C_\beta\mathscr D_a(H),
\qquad
\mathscr D_a(H)=
\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}
\sum_{\ell=1}^3
 |H_{ij}(u+ae_\ell)-H_{ij}(u)|^2.
\tag{SK6}
\]

Each coefficient is zero-extended on its own grid. DO24 allows
complex coefficients, arbitrary signs and support sizes, with a
constant independent of the chosen plane. The scalar trace
sector is excluded. The complete DO proof and its complete
nonauthor review were read for this application; its existing
source chain is retained rather than counted as a newly proved
critical estimate.

## 2. A source-dependent profile is a summable physical pairing

Fix a physical cube \(Q=c+(-L,L)^3\), \(L>0\), and a real
\(\rho\in C_c^\infty(Q)\). Let
\(\mathbb H_{ij}(u;y,z)\) be a smooth compactly supported symmetric
tensor, pointwise tracefree in \(u\), whose two source-coordinate
projections lie in a compact subset where \(\rho=1\). The stress
projection is also compact. Define its full response by

\[
\mathfrak R_a^{\rm M}(\mathbb H)=
b_a^2\sum_{v,w\in\mathbb Z^3}
\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}
\mathbb H_{ij}(u;av,aw)
 \mu[\widetilde Q_{ij}(u)\sigma_v\sigma_w].
\tag{SK7}
\]

This is a finite sum at every mesh. In particular,
\(\mathbb H(u;y,z)=H(u)f(y)g(z)\) gives exactly
\(\mu[T_a^0(H)\Phi_a(f)\Phi_a(g)]\). The notation also permits
source-dependent translations and center weights of \(H\).

Use the Fourier basis on \(Q\),
\(e_k(y)=\exp(i\pi k\cdot(y-c)/L)\), and let

\[
\mathbb H_{kl}(u)
 =(2L)^{-6}\int_{Q^2}
 \mathbb H(u;y,z)\overline{e_k(y)e_l(z)}\,dy\,dz.
\tag{SK8}
\]

The zero extension to the source torus is smooth. Globally on
\(\mathbb R^3\times\mathbb R^3\) one has the exact identity

\[
\mathbb H(u;y,z)=
\rho(y)\rho(z)
\sum_{k,l\in\mathbb Z^3}\mathbb H_{kl}(u)e_k(y)e_l(z).
\tag{SK9}
\]

Inside \(Q^2\), the Fourier sum equals \(\mathbb H\); multiplication
by \(\rho(y)\rho(z)\) changes nothing because of its source support.
Outside \(Q^2\) both sides are zero. Uniform Fourier convergence,
including every fixed derivative, follows by integration by parts
in the compact source coordinates.

Every Fourier coefficient is tracefree and has its stress support
inside the original stress projection. Substitution in SK7 gives

\[
\boxed{\quad
\mathfrak R_a^{\rm M}(\mathbb H)
 =\sum_{k,l}
 \mu\!\left[
 T_a^0(\mathbb H_{kl})
 \Phi_a(\rho e_k)\Phi_a(\rho e_l)\right].
\quad}
\tag{SK10}
\]

This identity does not change the state or move an Ising spin to
a nonlattice position. It is a Fourier expansion of a deterministic
coefficient evaluated at the original source vertices.

The crucial uniformity is

\[
\|\Phi_a(\rho e_k)\Phi_a(\rho e_l)\|_2
\le \sqrt3\,M\mathcal W(\rho)^2
\quad\hbox{for all }k,l.
\tag{SK11}
\]

Indeed \(|e_k|=1\), so SK3 and Hölder give this estimate with no
frequency factor. Taking absolute values over \(k,l\) below thus
does not take absolute values over the original spin pairs.
Both normalized field sums, with all their Ising cancellation,
are kept inside each physical pairing.

Suppose first that the stress projection and the support of
\(\rho\) lie on opposite strict sides of one legal coordinate
plane. Reflecting the stress to the source side, OS
Cauchy--Schwarz, SK6, and
\(\|A\|_\theta\le\|A\|_2\) give

\[
\left|
\mu[T_a^0(\mathbb H_{kl})
       \Phi_a(\rho e_k)\Phi_a(\rho e_l)]\right|
\le C_{\beta,M,\rho}\,
\mathscr D_a(\mathbb H_{kl})^{1/2}.
\tag{SK12}
\]

The actual reflection of the tensor includes its component signs;
it preserves pointwise trace and the right side of SK6. The two
field product is supported entirely on the source side.

For an integer \(s\ge0\), set \(Y=(y,z)\) and

\[
\mathcal J_{a,s}(\mathbb H)^2=
\sum_{|\alpha|\le s}\int_{Q^2}
\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}
\sum_{\ell=1}^3
\left|
\partial_Y^\alpha\mathbb H_{ij}(u+ae_\ell;Y)
-\partial_Y^\alpha\mathbb H_{ij}(u;Y)
\right|^2\,dY.
\tag{SK13}
\]

For \(s>3\), Fourier Cauchy--Schwarz and Parseval prove

\[
\sum_{k,l}\mathscr D_a(\mathbb H_{kl})^{1/2}
\le C_{L,s}\mathcal J_{a,s}(\mathbb H).
\tag{SK14}
\]

Here is the precise summability step. With
\(\langle(k,l)\rangle=(1+|k|^2+|l|^2)^{1/2}\),
the sum of \(\langle(k,l)\rangle^{-2s}\) is finite in six
dimensions when \(s>3\). Cauchy--Schwarz bounds the left side by
its square root times
\[
\left(\sum_{k,l}
 \langle(k,l)\rangle^{2s}
 \mathscr D_a(\mathbb H_{kl})\right)^{1/2}.
\]
The latter is controlled by SK13, since Fourier transformation
commutes with each actual coefficient difference, and the
derivative monomials of order at most \(s\) control the displayed
Fourier weight. All sums in the stress coordinate are finite.
This also proves absolute convergence of SK10 in the application.

Consequently \(s=4\) suffices for the physical bound

\[
\boxed{\quad
|\mathfrak R_a^{\rm M}(\mathbb H)|
\le C_{\beta,M,\rho,L}\mathcal J_{a,4}(\mathbb H)
\quad}
\tag{SK15}
\]

whenever the complete stress endpoints and the fixed source cutoff
have the stated separation. No pointwise estimate of a fused
four-spin kernel is used.

## 3. A surrounding annulus and a usable scale bound

Let the source support, including the chosen cutoff \(\rho\), lie
in \(B(c,r_*)\), with \(r_*\ge1\). Suppose the stress projection of
\(\mathbb H\) lies in
\[
R/2\le |u-c|\le 3R,\qquad R\ge64r_*,
\qquad 0<a\le\min(1/2,R/100).
\]
Use the six smooth angular functions from SH14, here denoted
\(w_\gamma((u-c)/|u-c|)\), \(\gamma=(j,\varepsilon)\). They sum
to one and their supports satisfy
\(\varepsilon(u_j-c_j)\ge |u-c|/3\).
Multiply the tensor coefficient at each of its actual centers:
\[
\mathbb H^\gamma(u;Y)=
w_\gamma((u-c)/|u-c|)\mathbb H(u;Y).
\]
All three diagonal entries receive the same multiplier at each
vertex. Hence the split is exact and every cap is tracefree.

For each cap choose a site plane
\(\varepsilon z_j=an_\gamma\) nearest
\(\varepsilon c_j+R/12\). A complete cap stress endpoint obeys
\[
\varepsilon(z_j-c_j)\ge R/6-a,
\]
and therefore lies beyond that plane by at least
\(R/12-3a/2>0\). All source spins lie on the opposite side, by
at least \(R/12-r_*-a/2>0\).
This checks the actual endpoint radius, including the off-diagonal
plaquette endpoints, rather than only the centers. It works for
any real \(c\); no reflection about \(c\) itself is needed.

Apply SK15 in each cap's own OS space and sum the six scalar
inequalities:

\[
\boxed{\quad
|\mathfrak R_a^{\rm M}(\mathbb H)|
\le C_{\beta,M,\rho,L}
\sum_\gamma\mathcal J_{a,4}(\mathbb H^\gamma).
\quad}
\tag{SK16}
\]

Different OS spaces are not combined into one Hilbert space.
The coefficients, rather than their deformation vector fields,
are partitioned; there are no omitted derivatives of an angular
cutoff in a strain identity.

A direct scale form will be used repeatedly. Suppose, for
\(|\alpha|\le4\),

\[
\|\partial_Y^\alpha\mathbb H\|_\infty\le A_R,\qquad
\|\nabla_u\partial_Y^\alpha\mathbb H\|_\infty\le A_R/R.
\tag{SK17}
\]

Constants depending on the fixed source cube can be absorbed into
\(A_R\). The angular derivative is \(O(R^{-1})\), so every unit
coefficient difference of every differentiated cap is at most
\(CaA_R/R\). There are \(O(a^{-3}R^3)\) relevant coefficient
differences, uniformly over their translated grids. The finite
source-coordinate integral therefore gives

\[
\boxed{\quad
|\mathfrak R_a^{\rm M}(\mathbb H)|
\le C_{\beta,M,\rho,L}\,a^{-1/2}R^{1/2}A_R .
\quad}
\tag{SK18}
\]

This is a deterministic smooth-coefficient estimate combined with
an original-state response estimate. Unlike an absolute sum over
external pairs, it contains no extra factor \(b_a^2a^{-6}\).

## 4. The Wick removal also extends to these profiles

Define \(\mathfrak R_a^{\rm C}(\mathbb H)\) by replacing the
expectation in SK7 with the actual tracefree angular four-spin
cumulant combination SR6, translated to the external labels
\(v,w\). Put
\(\mathfrak R_a^{\rm W}=\mathfrak R_a^{\rm M}
-\mathfrak R_a^{\rm C}\). Repeated labels are retained; no external
collision is deleted in this definition.

For a product coefficient \(H(u)h(y)j(z)\), the existing
SC15--SC22 theorem gives
\[
|\mathfrak R_a^{\rm W}(Hhj)|
\le C_{\beta,M}\frac{a^8}{b_a^2}
\|H\|_{1,a}\mathcal W_2(h)\mathcal W_2(j),
\qquad
\|H\|_{1,a}=
\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}|H_{ij}(u)|.
\tag{SK19}
\]
This is the already proved actual midpoint cancellation in the
two cross-pair products; no estimate for the connected part is
being inserted here.

For the Fourier sources,
\(\mathcal W_2(\rho e_k)\le C_{\rho,L}\langle k\rangle^2\).
At each actual stress center, Fourier Cauchy--Schwarz now gives
\[
\sum_{k,l}\langle k\rangle^2\langle l\rangle^2
 |(\mathbb H_{kl})_{ij}(u)|
\le C_L\left(
\sum_{|\alpha|\le8}\int_{Q^2}
|\partial_Y^\alpha\mathbb H_{ij}(u;Y)|^2\,dY
\right)^{1/2}.
\]
Indeed the product of the two quadratic weights is bounded by
\(\langle(k,l)\rangle^4\), and the sum of
\(\langle(k,l)\rangle^{-8}\) is finite in six dimensions.
After summing over the actual centers, SK10 and SK19 yield

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm W}(\mathbb H)|
&\le C_{\beta,M,\rho,L}\frac{a^8}{b_a^2}
 \mathcal P_{a,8}(\mathbb H),\\
\mathcal P_{a,8}(\mathbb H)
&=\sum_{i\le j}\nu_{ij}\sum_{u\in\Gamma_{ij}^a}
\left(
\sum_{|\alpha|\le8}\int_{Q^2}
|\partial_Y^\alpha\mathbb H_{ij}(u;Y)|^2\,dY
\right)^{1/2}.
\end{split}}
\tag{SK20}
\]

This part needs no support separation. With at most
\(O(a^{-3}R^3)\) actual stress centers, as in the annulus of
Section 3, and source derivatives through order eight bounded
by \(A_R\), it implies

\[
|\mathfrak R_a^{\rm W}(\mathbb H)|
\le C_{\beta,M,\rho,L}\frac{a^5}{b_a^2}R^3A_R.
\tag{SK21}
\]

All fixed-mesh rearrangements are justified by smooth Fourier
summability and finite original spin sums. The proof controls
the frequency weights by more source derivatives; it makes no
band-limited approximation and does not require lattice Fourier
frequencies to remain below a mesh-dependent cutoff.

## 5. Application to the exact source-center SCT expansion

Take fixed real or complex \(f,g\in C_c^\infty(B(c,r_0))\).
Choose the cube \(Q\), \(\rho\), and \(r_*\ge\max(1,r_0)\) as
above, once and for all. Let \(R\ge64r_*\).
For source coordinates \(y,z\), put
\[
m=(y+z)/2,\qquad d=m-c,\qquad w=u-m.
\]
Let \(F_R^\epsilon\), \(\epsilon\in\{0,a\}\), be exactly SR9:
\[
K_p(w)=2(p\cdot w)w-|w|^2p,\qquad
F_R^0=\mathcal C(\chi_RK_p),\qquad
F_R^a=\mathcal E^a(\chi_RK_p).
\]
The full correction, including its actual half-step differences,
is unchanged.

Define the following source-dependent profiles:

\[
\begin{split}
\mathbb H_{\rm rec}^\epsilon(u;y,z)
 &=f(y)g(z)\,
 \frac{F_R^\epsilon(w+d)-F_R^\epsilon(w-d)}2,\\
\mathbb H_k^\epsilon(u;y,z)
 &=f(y)g(z)\,
 \frac{(d\cdot\nabla)^{2k+1}}{(2k+1)!}
 F_R^\epsilon(w),\qquad k\ge0,\\
\mathbb H_{{\rm rem},N}^\epsilon(u;y,z)
 &=f(y)g(z)\,\mathcal R_{N,d}F_R^\epsilon(w),\qquad N\ge1.
\end{split}
\tag{SK22}
\]

The remainder is the complete SR14 integral:
\[
\mathcal R_{N,d}F(w)=
\frac1{2(2N)!}\int_0^1(1-t)^{2N}
\left[(d\cdot\nabla)^{2N+1}F(w+td)
+(d\cdot\nabla)^{2N+1}F(w-td)\right]\,dt.
\tag{SK23}
\]

All these profiles are smooth, symmetric, pointwise tracefree,
compact in the two source coordinates, and supported in the
common stress annulus \(R/2\le|u-c|\le3R\). For the remainder,
the centers \(m\mp td\) are at distance at most \(2r_0\) from \(c\).
The corrected support enlargement is at most \(a/2\). The imposed
radius and mesh restrictions therefore contain every actual
coefficient and endpoint used in Section 3.

The exact pair-midpoint inversion SR8--SR11, with its actual
half-lattice coset, gives separately for \({\rm X}={\rm M,C,W}\)

\[
\begin{split}
A_{a,R,c}^{\rm X,\epsilon}(f,g)
&=\mathfrak R_a^{\rm X}(\mathbb H_{\rm rec}^\epsilon),\\
&=\sum_{k=0}^{N-1}
 \mathfrak R_a^{\rm X}(\mathbb H_k^\epsilon)
 +\mathfrak R_a^{\rm X}(\mathbb H_{{\rm rem},N}^\epsilon).
\end{split}
\tag{SK24}
\]

Here \(A^{\rm M,\epsilon}\) is the literal full physical shell
pairing. The first Taylor term is exactly the existing SR25
source-center kernel sum, with every ordered source pair and
every midpoint parity class retained.

For each fixed source-derivative order, the profile estimates
needed in SK17 and SK21 are

\[
\begin{array}{c|c|c}
\text{profile}&
\|\partial_Y^\alpha\mathbb H\|_\infty&
\|\nabla_u\partial_Y^\alpha\mathbb H\|_\infty\\ \hline
\mathbb H_{\rm rec}^\epsilon&
C_{\alpha,f,g,r_0}|p|&
C_{\alpha,f,g,r_0}|p|R^{-1}\\
\mathbb H_k^\epsilon&
C_{\alpha,k,f,g,r_0}|p|R^{-2k}&
C_{\alpha,k,f,g,r_0}|p|R^{-2k-1}\\
\mathbb H_{{\rm rem},N}^\epsilon&
C_{\alpha,N,f,g,r_0}|p|R^{-2N}&
C_{\alpha,N,f,g,r_0}|p|R^{-2N-1}.
\end{array}
\tag{SK25}
\]

For completeness, \(y,z\) differentiation acts on \(f,g\), on
the bounded linear \(d\), or on the affine argument \(w\pm td\).
Each derivative of a factor \(d\) lowers its finite polynomial
degree but does not lower the derivative order already applied
to \(F_R^\epsilon\). Each derivative of its argument adds a
derivative of \(F_R^\epsilon\), which costs \(R^{-1}\).
Thus SR12--SR15 prove all rows, including derivatives of order
four and eight used above. For the first row one may use the
integral of the first directional derivative over \([-1,1]\).
Constants can depend on \(r_0\); no differentiable dependence on
a microscopic spin or a relative fused kernel is assumed.

SK18 therefore proves SK1 and, more explicitly,

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm M}(\mathbb H_k^\epsilon)|
 &\le C_k|p|\,a^{-1/2}R^{1/2-2k},\\
|\mathfrak R_a^{\rm M}(\mathbb H_{{\rm rem},N}^\epsilon)|
 &\le C_N|p|\,a^{-1/2}R^{1/2-2N}.
\end{split}}
\tag{SK26}
\]

All constants from here through SK30 include the fixed source
data, the M0 bound, and the cutoff. In particular the first
line is an estimate of the complete SR25 sum for \(k=0\),
not the sum of absolute values of its individual \(r\) terms.

SK21 separately proves

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm W}(\mathbb H_{\rm rec}^\epsilon)|
 &\le C|p|\frac{a^5}{b_a^2}R^3,\\
|\mathfrak R_a^{\rm W}(\mathbb H_k^\epsilon)|
 &\le C_k|p|\frac{a^5}{b_a^2}R^{3-2k},\\
|\mathfrak R_a^{\rm W}(\mathbb H_{{\rm rem},N}^\epsilon)|
 &\le C_N|p|\frac{a^5}{b_a^2}R^{3-2N}.
\end{split}}
\tag{SK27}
\]

Under the original additional condition \(a^5/b_a^2\to0\), every
one of these Wick terms vanishes at every fixed \(R\). Thus the
retained odd terms and the remainder may each be treated as
physical pairings before passing back to the fused channel. The
old common-profile Wick theorem alone had not given these
individual nonseparable comparisons.

## 6. Every retained term has a paid stencil interface

SH10 gives
\[
\|\partial^\gamma(F_R^a-F_R^0)\|_\infty
\le C_\gamma|p|a^2R^{-1-|\gamma|}.
\]
Apply exactly the derivative argument for SK25 to this difference.
For the recentered profile the amplitude \(A_R\) in SK17 is
\(C|p|a^2R^{-2}\); for the odd term \(k\) it is
\(C_k|p|a^2R^{-2k-2}\); for the remainder it is
\(C_N|p|a^2R^{-2N-2}\). Hence

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm M}
  (\mathbb H_{\rm rec}^a-\mathbb H_{\rm rec}^0)|
 &\le C|p|a^{3/2}R^{-3/2},\\
|\mathfrak R_a^{\rm M}
  (\mathbb H_k^a-\mathbb H_k^0)|
 &\le C_k|p|a^{3/2}R^{-2k-3/2},\\
|\mathfrak R_a^{\rm M}
  (\mathbb H_{{\rm rem},N}^a-\mathbb H_{{\rm rem},N}^0)|
 &\le C_N|p|a^{3/2}R^{-2N-3/2}.
\end{split}}
\tag{SK28}
\]

These are original-state, normalized two-field comparisons.
They are uniform in all \(R\ge64r_*\) subject to the displayed
mesh condition. In the first line SK24 identifies the left side
with the corrected-minus-continuous complete physical SCT shell.
The improved radius power uses the exact two-leg inversion; no
inversion symmetry of the full smeared source product is assumed.

For the connected channel the same comparison follows by also
paying the Wick difference, for which SK21 gives

\[
\begin{split}
|\mathfrak R_a^{\rm W}
  (\mathbb H_{\rm rec}^a-\mathbb H_{\rm rec}^0)|
 &\le C|p|\frac{a^7}{b_a^2}R,\\
|\mathfrak R_a^{\rm W}
  (\mathbb H_k^a-\mathbb H_k^0)|
 &\le C_k|p|\frac{a^7}{b_a^2}R^{1-2k},\\
|\mathfrak R_a^{\rm W}
  (\mathbb H_{{\rm rem},N}^a-\mathbb H_{{\rm rem},N}^0)|
 &\le C_N|p|\frac{a^7}{b_a^2}R^{1-2N}.
\end{split}
\tag{SK29}
\]

For each fixed radius these errors vanish under
\(a^5/b_a^2\to0\). The first Wick bound grows with \(R\), so the
uniform-all-radius claim in SK28 is asserted for the physical
response; it is not silently assigned to its separate connected
and Wick pieces.

At the target pure power \(b_a=ca^{3-\Delta}\), SK27 has its usual
mesh factor \(a^{2\Delta-1}\), and SK29 has factor
\(a^{2\Delta+1}\). Neither condition has been used to select or
prove a value of \(\Delta\).

## 7. The first center kernel retains both annular contributions

For a constant displacement \(d\), retain exactly SR32:
\[
L_{p,d}(w)=2(p\cdot d)w+2(p\cdot w)d-2(d\cdot w)p,\qquad
W_{R,p,d}(w)=((d\cdot\nabla)\chi_R(w))K_p(w).
\]
The first is an affine dilation plus rotation. Both strain
operators commute with ordinary physical derivatives, so
\[
(d\cdot\nabla)F_R^\epsilon
=\mathcal E^\epsilon(\chi_RL_{p,d})
 +\mathcal E^\epsilon(W_{R,p,d}),
\qquad \mathcal E^0=\mathcal C.
\]
In the first center profile \(\mathbb H_0^\epsilon\), insert
the actual \(d=(y+z)/2-c\) and evaluate these two profiles at
\(u-(y+z)/2\). This gives an exact sum of two nonseparable
source-dependent profiles, denoted
\(\mathbb H_{\rm sim}^\epsilon\) and
\(\mathbb H_{\rm shift}^\epsilon\).

Each piece separately obeys the \(k=0\) derivative bounds in
SK25 and the corrected-difference bounds used in SK28. Indeed
both vector fields are \(O(|p||d|R)\), with the corresponding
scaled derivative bounds. Their conformal strains vanish in
the interior: one is affine there and the other is zero there.
The corrected affine strain is also exactly zero there. Thus
their supports satisfy the same strict annular separation.
Consequently

\[
\boxed{\begin{split}
|\mathfrak R_a^{\rm M}(\mathbb H_{\rm sim}^\epsilon)|
 +|\mathfrak R_a^{\rm M}(\mathbb H_{\rm shift}^\epsilon)|
 &\le C|p|a^{-1/2}R^{1/2},\\
|\mathfrak R_a^{\rm M}
  (\mathbb H_{\rm sim}^a-\mathbb H_{\rm sim}^0)|
 +|\mathfrak R_a^{\rm M}
  (\mathbb H_{\rm shift}^a-\mathbb H_{\rm shift}^0)|
 &\le C|p|a^{3/2}R^{-3/2}.
\end{split}}
\tag{SK30}
\]

Their separate Wick bounds are respectively the \(k=0\) instances
of SK27 and SK29. No unproved cancellation between the two
annular responses is used for these paid comparisons.

The nonzero coefficient witness SR34 continues to apply:
for \(p=d=e_1\) at \(w=re_2\),
\(\mathcal C(W)_{11}=-2r\chi'(r/R)/(3R)\).
Thus SK30 estimates the actual cutoff-shift term; it does not
remove it because the interior derivative of \(K_p\) is a
similarity.

## 8. An exact translation identity and its paid continuum derivative

There is a further compatibility relation for complete physical
pairings. It is useful when comparing a first center derivative
with a putative compact Ward identity.

Write
\(\mathcal A_a(H;f,g)=\mu[T_a^0(H)\Phi_a(f)\Phi_a(g)]\).
Integer translation invariance gives exactly, for \(h\in a\mathbb Z^3\),
\[
\mathcal A_a(H(\cdot-h);f,g)
=\mathcal A_a(H;f(\cdot+h),g(\cdot+h)).
\]
For a coordinate direction set
\[
D_{a,j}^{\rm c}q=
\frac{q(\cdot+ae_j)-q(\cdot-ae_j)}{2a},
\qquad
C_{a,j}^{\rm c}q=
\frac{q(\cdot+ae_j)+q(\cdot-ae_j)}2.
\]
Subtracting the two exact translations gives the finite identity

\[
\boxed{\quad
\mathcal A_a(D_{a,j}^{\rm c}H;f,g)
+\mathcal A_a(H;D_{a,j}^{\rm c}f,C_{a,j}^{\rm c}g)
+\mathcal A_a(H;C_{a,j}^{\rm c}f,D_{a,j}^{\rm c}g)=0.
\quad}
\tag{SK31}
\]

All actual vertex and plaquette grids are preserved by these
integer translations. This is not a Ward identity with an assumed
continuum stress normalization.

For \(H=F_R^\epsilon(\cdot-c)\), or for either common-center
first-derivative annular piece, the Taylor differences
\(D_{a,j}^{\rm c}q-\partial_jq\) and
\(C_{a,j}^{\rm c}q-q\) have their usual \(O(a^2)\) bounds with
controlled smooth derivatives. The source supports enlarge only
by \(a\), so the strict cap separation remains valid. The OS
bound SK6 and SK3 therefore give, for the SCT profile,

\[
\begin{split}
&\left|
\mathcal A_a(\partial_jF_R^\epsilon(\cdot-c);f,g)
+\mathcal A_a(F_R^\epsilon(\cdot-c);\partial_jf,g)
+\mathcal A_a(F_R^\epsilon(\cdot-c);f,\partial_jg)
\right|\\
&\hspace{25mm}\le
C_{f,g,r_*,M}|p|\,a^{3/2}R^{3/2}.
\end{split}
\tag{SK32}
\]

To track the powers explicitly, the differentiated profile error
has coefficient size \(Ca^2|p|R^{-2}\) and spatial gradient
\(Ca^2|p|R^{-3}\), so its response is at most
\(C|p|a^{3/2}R^{-3/2}\). The source interpolation errors have
uniform fourth norm \(O(a^2)\), while the original shell OS norm
is \(O(|p|a^{-1/2}R^{3/2})\). Those terms give the displayed
larger bound. Products of two source errors are included by the
same estimates. These arguments are uniform for
\(\epsilon=0\) and the mesh-dependent corrected \(\epsilon=a\).

Multiplying SK32 by \(d_j\), summing, and using the exact
similarity-plus-cutoff-shift decomposition gives

\[
\begin{split}
&\mathcal A_a(\mathcal E^\epsilon(\chi_RL_{p,d})(\cdot-c);f,g)
+\mathcal A_a(\mathcal E^\epsilon(W_{R,p,d})(\cdot-c);f,g)\\
&\quad+
\mathcal A_a(F_R^\epsilon(\cdot-c);(d\cdot\nabla)f,g)
+\mathcal A_a(F_R^\epsilon(\cdot-c);f,(d\cdot\nabla)g)
=O(|p||d|a^{3/2}R^{3/2}).
\end{split}
\tag{SK33}
\]

Here \(d\) is constant. This common-center relation is not
identified with the pair-dependent SR25 sum; that sum is
handled by SK22--SK30. SK33 shows exactly why knowledge of a
cutoff similarity response alone does not dispose of the
cutoff-shift term: the source-translated SCT responses remain
in the relation. Its fixed-\(R\) lattice-to-continuous derivative
error is now paid without assuming any stress response limit.

## 9. What has and has not been closed

The previous SR27 absolute source-pair norm is not used anywhere
in SK1--SK33. The new result is an actual response estimate
derived from M0 and the already established original-model OS
theorem. It replaces a coefficient-only gain by the complete
two-field bound SK1, and closes the nonseparable source-sum
interfaces in SK27--SK30.

For every fixed \(N\) and \(R\), SK28 and SK29 allow the continuous
or corrected first kernel and remainder to be used interchangeably
in the original mesh limit. The full physical stencil comparison
is even uniform over the enclosing radii. The actual signed
leading response and the outer limit have not been paid.

In particular the known remainder estimate is
\[
|E_{N,a,R,c}^{\rm M}|
\le C_N|p|a^{-1/2}R^{1/2-2N}.
\]
At every fixed \(R\) it still has a negative mesh power. Choosing
a larger but fixed \(N\) cannot change that. A simultaneous
condition \(a^{1/2}R^{2N-1/2}\to\infty\) would make this one
bound vanish, but does not prove the natural mesh-first,
radius-second limit and says nothing about the leading term.
No such simultaneous window is substituted for the required
limit order.

The narrow next estimate can now be stated in physical terms:
obtain a mesh-uniform signed bound for the original
source-dependent even annular profiles in SK22, or directly for
their finite sum, with enough radius control to pay the remaining
Taylor tail. It need not bound each microscopic external pair or
the stronger SR27 absolute norm. For the first kernel, both
profiles in SK30 must be retained, unless a further actual
response identity pays their sum.

Higher external degree has two distinct aspects. The Fourier
method itself extends to any fixed number of source coordinates,
using more source derivatives and the corresponding fixed field
moments. But the exact source-pair inversion underlying SK24 is
specific to two external spins. It does not remove the genuine
six-variable fused block in a generic four-field insertion.
This manuscript asserts no higher-degree SCT cancellation.

General Schwartz sources do not have the strict support
separation required by SK12 and SK16. The Fourier identity at
fixed compact truncation is harmless, but no uniform weighted
tail estimate is supplied here. An unknown negative mesh power
cannot be used to discard the tails after taking the inner
limsup.

## 10. Source, failure, and collaboration record

The author read AGENTS.md, ENTRY.md, input/problem.md and
input/README.md completely at the stated owned baseline.
AGENTS2.md was not opened. Other units and shared files were
not modified.

| Source | Actual read scope and use |
|---|---|
| sct-center-response.md | Complete SR1--SR34 and all prose. Actual centered kernels, exact inversion, source-center Taylor formula, remainder, and the indispensable annular cutoff-shift term. |
| shell-cancellation-response.md | Complete SC1--SC31 and all prose. Original tensor, actual Wick cancellation, complex source seminorms, finite-mesh partition, and the same-mesh M0 simplification. |
| moment-transfer.md | Complete M1--M18 and all prose. Self-contained finite-current pairing proof, complex/envelope fourth moment, exact lattice translations, and the sufficiently-small-mesh arbitrary-bump range. |
| diagonal-os-response.md | Complete DO1--DO28 and all prose. Adopt DO24--DO25 for the actual pointwise-tracefree tensor; all native plane, full-endpoint, and complex-profile requirements were checked. No scalar trace or new low-energy estimate is imported. |
| review-diagonal-os-response.md | Complete review. Checked the nonauthor reconstruction of actual diagonal and plaquette geometry, full-coordinate OS scope, and retained proof/source chain. |
| conformal-shell-phase.md | Sections 1--5 completely, SH1--SH21; also the opening of Section 6 through SH22. Actual correction and its every fixed derivative, six-cap coefficient partition, strict plane selection, and original OS versus ordinary norm distinction. Later Section 6 prose and its source appendix were not needed anew. |

There is no new external critical estimate in this manuscript.
The Fourier summability proof is explicitly given by
Cauchy--Schwarz and Parseval; no abstract kernel theorem,
nuclear-space hypothesis, or continuum stress theorem is used.
The prior critical inputs remain within the reviewed local
theorems just listed.

Failure and scope record:

* Applying the ordinary or OS bound to each external spin pair
  separately would add a factor \(b_a^2a^{-6}\). SK10 avoids it
  by reconstructing two complete normalized fields.
* A Fourier expansion alone would not suffice if the field
  moment constants grew with frequency. SK11 uses the actual
  absolute-envelope moment theorem to remove that dependence.
* The Wick estimate does have derivative-frequency weights.
  These are paid by source derivatives through order eight in
  SK20, rather than being omitted from the Fourier sum.
* The cap is a multiplier of the tensor coefficient at its
  actual center. Partitioning the vector field before taking
  its strain would produce additional terms.
* The improved \(R\) power is now a physical response bound,
  but its remaining \(a^{-1/2}\) is not a uniform fused-kernel
  estimate and is not repaired by choosing a fixed Taylor order.
* The cutoff-shift profile remains in the first kernel and in
  the independent translation compatibility relation. Affine
  conformal strain in the interior does not remove it.

Root requested a whole physical pairing that preserves source
cancellation, rather than another unproved pointwise norm
criterion. The Fourier source-coordinate construction, its
frequency-independent field bound, the actual SK1 radius
estimate, and the SK27--SK30 interfaces were derived in this
branch and reported before review. This coordination is
disclosed; a later review is nonauthor, not described as blind.

No numerical experiment or old checker was run. The new claims
are analytic coefficient decompositions, physical OS estimates,
and exact lattice-translation identities with explicit errors.
This branch writes only this manuscript and its designated
handoff. Navigation, source ledger, publication and forum
communication remain with root.
