# A signed junction spectrum in an actual Ising cylinder

Research date: 2026-10-08. An exact rational certificate shows that the junction response kernel need not have a positive longitudinal spectral measure, even for an actual compatible free Ising cylinder with the physical positive vertical tensor, a literal one-bond sign flip, and a compensated reflection exchanging the two plateaus. The example has \(\tanh\beta_0=1/10\), strictly below the cubic critical coupling. It is a critically dominated finite-cylinder obstruction, not a claim about the full critical junction or the native critical vector tail.

The certificate tests a polynomial square directly. It does not treat a numerical critical temperature or floating-point eigenvector signs as exact. Its verification uses only integers and rational numbers, with outward-rounded dyadic interval arithmetic.

## Physical cylinder

Take the free transverse set

\[
W=\{0,1,2\}\times\{0,1\},
\qquad
\beta_0=\operatorname{artanh}(1/10),
\qquad R=e^{2\beta_0}=11/9.
\tag{1}
\]

Repeat this cross-section along \(z\in\mathbb Z\), with every longitudinal bond equal to \(+\beta_0\). Within each transverse slice, all four horizontal couplings equal \(+\beta_0\). The three vertical-in-the-slice rungs all have magnitude \(\beta_0\) and, ordered by \(x=0,1,2\), have signs

\[
\kappa_-:(+,-,-),\qquad
\kappa_+:(+,+,-).
\tag{2}
\]

Thus the two actual straight-twist positions differ only on the central rung. Put

\[
X(s)=s_{1,0}s_{1,1}.
\]

The compensated transverse transformation

\[
(Us)_{x,y}=(-1)^y s_{2-x,y}
\tag{3}
\]

preserves the free cross-section, exchanges the two fields, preserves the common longitudinal kernel, and sends \(X\) to \(-X\). This is the actual compatible unit-shift geometry; no replacement transfer matrix is introduced.

For completeness, \(\beta_0<\beta_c(\mathbb Z^3)\) follows without a numerical value for \(\beta_c\). At \(\beta_1=\operatorname{artanh}(1/8)>\beta_0\), the influence of one neighboring spin on a heat-bath conditional is at most \(\tanh\beta_1=1/8\). The sum of its six influences is at most \(3/4<1\); iterating the comparison gives uniqueness and zero spontaneous magnetization. Hence \(\beta_1\le\beta_c\), and the strict inequality for \(\beta_0\) follows. All couplings of (1)–(2) are consequently critically dominated.

## Exact cross-spectral representation

Let \(D_\pm\) be the physical diagonal slice weights and let

\[
B(s,t)=\exp\!\left(\beta_0\sum_{x\in W}s_xt_x\right),
\qquad
T_\pm=D_\pm^{1/2}BD_\pm^{1/2}.
\]

The vertical tensor is positive definite. The two matrices are related by \(T_-=UT_+U\), so their Perron eigenvalue is the same \(\Lambda\). Write their positive Euclidean unit Perron vectors as \(\psi_-,\psi_+\), with \(\psi_-=U\psi_+\), and put

\[
P=T_+/\Lambda,\qquad
O=\langle\psi_-,\psi_+\rangle>0,
\qquad b=\tanh\beta_0.
\tag{4}
\]

The physical sharp junction has \(\kappa_-\) below and at row zero and \(\kappa_+\) from row one upward. Its row-one law is the normalized local tilt of the midpoint product law:

\[
\pi_J(s)=\frac{e^{\beta_0X(s)}\psi_-(s)\psi_+(s)}{O\cosh\beta_0}.
\tag{5}
\]

Indeed \(\langle\psi_-,X\psi_+\rangle=0\) by (3). Equation (5) gives \(\mu_J(X_1)=b\). To its right, the physical finite-cylinder chain has transition

\[
\mathsf K_+(s,t)=P(s,t)\frac{\psi_+(t)}{\psi_+(s)}.
\]

Define the actual junction response

\[
K_j=\operatorname{Cov}_{\mu_J}(X_1,X_{1+j}),\qquad j\ge0.
\]

Using (5) and that conditional transition, and then the binary identity
\((X-b)e^{\beta_0X}=X/\cosh\beta_0\), proves

\[
\boxed{
K_j=
\frac{\langle X\psi_-,P^jX\psi_+\rangle}
{O\cosh^2\beta_0},\qquad j\ge0.
}
\tag{6}
\]

The left vector is orthogonal to the Perron vector, so the constant mode contributes zero. Equation (6) is a cross-spectral representation of the actual physical kernel. The spectral theorem for positive \(P\) makes its eigenvalues positive, but does not make its two-vector weights nonnegative.

The exact junction Ward identity and the allocation fold still apply at \(\beta_0\). In particular the even extension obeys \(K_j=K_{-j}\ge0\), and \(K_0=\operatorname{sech}^2\beta_0\). The obstruction below is therefore compatible with all those pointwise positivity statements.

For any real polynomial \(p(x)=\sum_{i=0}^d a_i x^i\), (6) gives

\[
\sum_{i,j=0}^d a_i a_jK_{i+j}
=\frac{\langle X\psi_-,p(P)^2X\psi_+\rangle}
{O\cosh^2\beta_0}.
\tag{7}
\]

If \(K_j\) were the moments of a positive measure on \([0,1]\), this quantity would equal \(\int p(\lambda)^2d\rho(\lambda)\ge0\). The saved exact certificate constructs a rational polynomial of degree \(19\) for which (7) is strictly negative.

## Integer transfer and symmetry quotient

Order the six vertices as \((0,0),(0,1),(1,0),(1,1),(2,0),(2,1)\). Represent a spin configuration by its six bits. Let \(E_+(s)\) be the sum of its seven signed transverse bond products in the plus field. It is an odd integer in \([-7,7]\). For two spin configurations, define

\[
e(s,t)=\frac{13+s\cdot t+E_+(t)}2\in\{0,\ldots,13\},
\qquad
M^{\rm full}_{s,t}=11^{e(s,t)}9^{13-e(s,t)}.
\tag{8}
\]

This is exactly the positive scalar multiple

\[
M^{\rm full}=99^{13/2}BD_+.
\]

The physical normalized transfer \(P\) is similar to \(M^{\rm full}/\lambda\), where \(\lambda\) is the Perron eigenvalue of this integer matrix. Thus no approximation to the Ising vertical interactions enters (8).

Global spin reversal and interchange of the two \(y\)-layers commute with the field and the transfer, and preserve \(X\). Their group has \(20\) orbits on the \(64\) spin states. Denote an orbit by \(o\), its cardinality by \(n_o\), and one representative by \(s_o\). On invariant functions the exact quotient transfer is

\[
M_{o,o'}=\sum_{t\in o'}M^{\rm full}_{s_o,t}.
\tag{9}
\]

The program verifies that the sum is independent of the representative. The positive Perron vector is invariant under the group, so the quotient retains the physical ground state and both vectors in (6). The compensated map (3) permutes these orbits; write its permutation as \(u(o)\).

Let \(E_{\rm mid}=E_+-X\), and define the positive integer midpoint weight

\[
d_o=11^{(6+E_{\rm mid}(s_o))/2}
9^{6-(6+E_{\rm mid}(s_o))/2}
=99^3D_{\rm mid}(s_o).
\tag{10}
\]

Let \(r>0\) be a right Perron vector of \(M\), and let \(X\) also denote its diagonal orbit values. Similarity by \(D_+^{1/2}\), followed by (3), transforms the numerator and overlap in (7) into

\[
\mathcal N_p(r,\lambda)
=\sum_o n_o d_o X_o r_{u(o)}
\left[p(M/\lambda)^2Xr\right]_o,
\qquad
\mathcal O(r)=\sum_o n_od_or_{u(o)}r_o>0.
\tag{11}
\]

All common positive normalization factors cancel. In particular,

\[
\boxed{
\sum_{i,j=0}^{19}a_i a_jK_{i+j}
=\frac{\mathcal N_p(r,\lambda)}
{\cosh^2\beta_0\,\mathcal O(r)}.
}
\tag{12}
\]

The sign of the integer/rational expression in (11) is therefore exactly the sign of the physical polynomial-square moment test.

## Exact Perron enclosure

The [saved witness](../work/junction-kernel-spectral-certificate.json) supplies a positive dyadic candidate \(v\), with denominator \(2^{1024}\), and the \(19\) dyadic roots of \(p\), also with denominator \(2^{1024}\). The last root is exactly one. These are merely fixed rational choices for a test vector and a test polynomial. Their numerical discovery is not an assumption in the proof.

Here is the exact error bound used to enclose the true Perron data. For any positive candidate \(v\), set

\[
\ell=\min_i\frac{(Mv)_i}{v_i},\qquad
h=\max_i\frac{(Mv)_i}{v_i},\qquad
R_v=h/\ell,
\]

\[
\gamma=
\frac{\sum_j(\min_i M_{ij})v_j}
{\max_i(Mv)_i}.
\tag{13}
\]

The elementary Perron comparison gives \(\ell\le\lambda\le h\). Normalize the actual Perron vector so \(\min_i r_i/v_i=1\), and write \(Q=\max_i r_i/v_i\). The stochastic matrix

\[
A_{ij}=\frac{M_{ij}v_j}{(Mv)_i}
\]

has the common coordinate minorant
\(\eta_j=(\min_iM_{ij})v_j/\max_i(Mv)_i\), whose total mass is \(\gamma\). Applied to numbers in \([1,Q]\), two rows of \(A\) can therefore differ by at most \((1-\gamma)(Q-1)\). The two extreme Perron equations imply

\[
Q\le R_v[1+(1-\gamma)(Q-1)].
\]

Whenever \(1-R_v(1-\gamma)>0\), this gives the rational enclosure

\[
\boxed{
v_i\le r_i\le Q_*v_i,
\qquad
Q_*:=\frac{R_v\gamma}{1-R_v(1-\gamma)}.
}
\tag{14}
\]

The verifier computes every quantity in (13)–(14) with exact integers and fractions. On the saved candidate it checks

\[
\gamma>1/10,
\qquad R_v-1<2^{-1000},
\qquad Q_*-1<2^{-1000}.
\tag{15}
\]

Thus the Perron enclosure is a proved consequence of the displayed positive matrix and rational candidate, not an estimated eigensolver tolerance.

## Directed interval certificate

The [verifier](../work/junction-kernel-spectral-certificate.py) encloses each component of \(r\) by (14) and each entry of \(M/\lambda\) between \(M_{ij}/h\) and \(M_{ij}/\ell\). It evaluates the two successive copies of the factored polynomial \(p\), then the bilinear sum (11), using a common dyadic grid of denominator \(2^{1536}\).

For multiplication, it takes the minimum and maximum of the four endpoint products, rounds the lower endpoint down, and rounds the upper endpoint up. Rational conversion uses the same directed integer quotients. Addition and subtraction of interval endpoints are exact. All dependencies between \(r\) and \(\lambda\) may be discarded for this enclosing computation: the true simultaneous values remain inside the resulting interval.

The saved computation certifies

\[
\boxed{
\mathcal N_p(r,\lambda)\le-2^{-419}<0.
}
\tag{16}
\]

The positive denominator in (12) therefore proves the strict negative polynomial-square moment test. Only moments \(K_0,\ldots,K_{38}\) occur. The actual finite transfer and its physical stationary/junction normalization are retained throughout.

From the repository root, the verification command is

```sh
uv run --no-project python research/critical-3d-ising-conformal-limit-defect/work/junction-kernel-spectral-certificate.py
```

Its normal verification path imports no numerical package. The optional discovery path uses `mpmath` only to propose the frozen dyadic data and then invokes this same exact verifier. The saved verification reports \(20\) orbits, polynomial degree \(19\), moment degree \(38\), interval precision \(1536\) bits, and the bounds (15)–(16).

The reviewed artifacts have the following identifiers:

* Verifier SHA-256: `fe47189c002987f1a0580e5628db9e33345c083550e9fccba086ef1e83ee617e`.
* Witness SHA-256: `0cef7b42e222de066434c35616e95fb895f73ce6fdeaaabb0a96ab455a45064c`.

These hashes identify the exact files checked in the independent review below.

## Consequence for complete monotonicity

The negative test proves directly that \((K_j)_{j\ge0}\) is not the moment sequence of a positive measure on \([0,1]\). It also rules out complete monotonicity of this sequence, without relying on a converse spectral theorem.

Indeed define the polynomial functional \(\mathcal L(x^j)=K_j\). If all alternating finite differences were nonnegative, then

\[
\mathcal L\bigl(x^n(1-x)^m\bigr)
=(-1)^m\Delta^mK_n\ge0
\]

for every \(m,n\ge0\). For a nonnegative polynomial \(f\), its Bernstein polynomial

\[
B_Nf(x)=\sum_{j=0}^N f(j/N)\binom Nj x^j(1-x)^{N-j}
\]

would satisfy \(\mathcal L(B_Nf)\ge0\). For fixed polynomial \(f\), \(B_Nf\) has degree at most \(\deg f\) and converges coefficientwise to \(f\): this follows by expanding the binomial moments in falling factorials. Thus \(\mathcal L(f)\ge0\). Taking \(f=p^2\) contradicts (12)–(16).

This conclusion does not contradict the pointwise nonnegativity and evenness of \(K\), or positivity of the physical transfer operator. Nor does it address whether the even extension has a different positive Fourier representation. The excluded representation is specifically the positive longitudinal moment measure used for stationary one-slice autocovariances.

## Scope and review

The obstruction is an actual compatible free cylinder with Ising tensor-product longitudinal interactions and a one-bond geometric sign change, at the exact weakened coupling (1). It shows that those structural ingredients, together with the exact finite relocation identities and allocation association, do not imply a positive junction moment measure throughout the critically dominated class.

It does not prove failure of that property for a cylinder whose couplings are all exactly \(\beta_c\), or for the full critical junction. It does not refute a specialized estimate using additional homogeneous critical geometry. In particular, it neither settles the sign of the half-diagonal third-response correction in [junction-ward-response.md](../work/junction-ward-response.md) nor proves or disproves the native vector's little-o inverse-square decay or second inverse-gap endpoint.

Only this new finite-cylinder certificate was computed. No old scan, navigation file, or commit is involved. The [independent actual-source and exact-certificate review](junction-kernel-spectral-obstruction-review.md) passed equations (1)–(16), the complete-monotonicity argument, the full verifier and witness, and a separate execution of the new exact verification. Both artifact hashes matched. The sole requested clarification made the transverse coupling magnitudes explicit; no formula, verifier, or witness correction was required.
