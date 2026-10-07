# A finite-lattice reflection certificate for connected four-point functions

Date: 2026-10-07. This note gives an exact finite-mesh inequality in the prescribed nearest-neighbor Ising state and a conditional passage to the original non-Gaussian requirement. The inequality does not construct a critical limit or prove the required stress estimates. Its purpose is to expose two concrete quantities that would suffice, without first constructing a continuum stress field or a radial dilation operator.

## 1. Reflection positivity used here is an exact lattice fact

Use a site reflection

\[
\theta(x_0,x_1,x_2)=(-x_0,x_1,x_2),\qquad
H_+=\{x\in\mathbb Z^3:x_0>0\}.
\]

For a real function of finitely many spins in \(H_+\), let \(\theta F\) be the same function of the reflected spins. In a finite free box symmetric about the plane \(x_0=0\), condition on all spins in that plane. There are no nearest-neighbor edges from the strict positive half to the strict negative half. The conditional measures on the two halves are independent and related by reflection. Hence

\[
\langle\theta F\,G\rangle
=\mathbb E_{\mathrm{plane}}
\left[\mathbb E(F\mid\mathrm{plane})
\mathbb E(G\mid\mathrm{plane})\right].
\tag{1}
\]

In particular \(\langle\theta F\,F\rangle\ge0\). Every finite-support spin function is bounded at a fixed mesh, so the inequality passes to the specified free-boundary infinite-volume state. This argument is valid for every fixed finite inverse temperature; no critical exponent or continuum rotational symmetry is used.

Define the positive semidefinite bilinear form

\[
(F,G)_\theta=\langle\theta F\,G\rangle.
\tag{2}
\]

Its quotient by null vectors satisfies Cauchy–Schwarz. Only real functions are needed below. For a tensor candidate, \(\theta F\) always means reflection of the actual spin functional, including the effect on its difference stencils. In a continuum tensor description this induces the usual index-reflection signs; they must not be omitted by relabeling a tensor component as a scalar.

## 2. Exact quadratic-pair decomposition

Take finitely many pairs \((x_r,y_r)\) in \(H_+\), real coefficients \(w_r\), and put

\[
P=\sum_r w_r\sigma_{x_r}\sigma_{y_r},\qquad
\widetilde P=P-\langle P\rangle.
\tag{3}
\]

The coefficients can contain every mesh-dependent field normalization and smooth-test weight. Repeated pairs, or even a repeated site within a pair, cause no algebraic ambiguity: they are treated using their actual spin products. The later separated-pair application uses distinct sites.

The specified quadratic coefficient list is part of the data. Below, \(N_W(P)\) and \(K_4(P)\) are shorthand for the forms of that list, rather than representation-independent functions of a spin random variable. For example, \(\sigma_x^2=1\), but the quadratic representation \(P=\sigma_x^2\) has \(N_W(P)=2G(\theta x,x)^2\) and \(K_4(P)=-N_W(P)\); the representation as a pure constant has neither term. Their sum and the centered observable are representation independent. Equation (11) fixes the pair representation when smears are used.

Because the free zero-field state is spin-flip symmetric, its one-point functions vanish. Write

\[
G(u,v)=\langle\sigma_u\sigma_v\rangle,
\]

\[
U_4(u,v,z,w)=\langle\sigma_u\sigma_v\sigma_z\sigma_w\rangle
-G(u,v)G(z,w)-G(u,z)G(v,w)-G(u,w)G(v,z).
\tag{4}
\]

These definitions include coincident lattice arguments. Set

\[
\begin{aligned}
N_W(P)&=\sum_{r,s}w_rw_s\big[
G(\theta x_r,x_s)G(\theta y_r,y_s)
+G(\theta x_r,y_s)G(\theta y_r,x_s)\big],\\
K_4(P)&=\sum_{r,s}w_rw_s
U_4(\theta x_r,\theta y_r,x_s,y_s).
\end{aligned}
\tag{5}
\]

Expanding (3), inserting (4), and using reflection invariance to cancel the within-pair contraction gives the exact identity

\[
\boxed{\|\widetilde P\|_\theta^2=N_W(P)+K_4(P).}
\tag{6}
\]

The centering in (3) is useful: no lattice angular identity or exact cancellation of the pair mean is needed. It also prevents a disconnected within-pair term from being mistaken for a connected four-point contribution.

### Positivity of the Wick reference

The matrix \(G(\theta x,y)\), with \(x,y\) in the finite positive support, is positive semidefinite by (1) applied to linear spin functions. Represent it as a Gram matrix \((v_x,v_y)\). In the symmetric tensor square, set

\[
q_{xy}=\frac{v_x\otimes v_y+v_y\otimes v_x}{\sqrt2}.
\]

Then

\[
(q_{xy},q_{uv})
=G(\theta x,u)G(\theta y,v)
+G(\theta x,v)G(\theta y,u).
\]

Consequently

\[
N_W(P)=\left\|\sum_rw_rq_{x_ry_r}\right\|^2\ge0.
\tag{7}
\]

This proof needs no Gaussian replacement of the Ising measure. The reference is simply the explicit Wick quadratic form made from its own two-point function.

## 3. The finite-mesh certificate

Let \(A\) be any real finite-support spin observable in the same positive half. It can be a centered, mixed, or otherwise normalized stress candidate. Put

\[
\widetilde A=A-\langle A\rangle,
\quad m_A^2=\langle\theta\widetilde A\,\widetilde A\rangle,
\quad B(A,P)=\langle\theta\widetilde A\,\widetilde P\rangle.
\tag{8}
\]

If \(m_A^2>0\), reflection Cauchy–Schwarz and (6) give

\[
\boxed{
K_4(P)\ge\frac{|B(A,P)|^2}{m_A^2}-N_W(P).
}
\tag{9}
\]

If \(m_A^2=0\), then \(B(A,P)=0\), and no division is made. For any known constant \(M>0\) satisfying \(m_A^2\le M^2\), the uniform version is valid in both cases:

\[
\boxed{
K_4(P)\ge\frac{|B(A,P)|^2}{M^2}-N_W(P).
}
\tag{10}
\]

Indeed \(|B|^2\le m_A^2\|\widetilde P\|_\theta^2\le M^2\|\widetilde P\|_\theta^2\). The auxiliary observable \(A\) need not be a polynomial of bounded degree, need not have a continuum law limit, and need not have bounded ordinary variance. It must be a genuine spin function supported in the positive half so that the same mixed reflection form applies.

The coefficients \(w_r\) may have either sign. Thus (9) can detect a positive projection of \(U_4\) even when a separate Ising inequality constrains its pointwise sign. There is no sign claim about individual entries of \(U_4\).

## 4. Passage using exactly the original smeared moment quantifiers

The target problem does not require pointwise convergence of rescaled lattice correlations. It requires convergence of all mixed moments of smooth smears. A limit argument for (10) must respect that distinction.

Fix finitely many real \(f_j,g_j\in C_c^\infty\) supported at a positive physical distance from the reflection plane, and set

\[
P_a=\sum_{j=1}^N w_j\Phi_a(f_j)\Phi_a(g_j).
\tag{11}
\]

At a fixed mesh this is a finite spin-pair sum of the form (3), including all its normalization factors. Reflection sends a smear to \(\Phi_a(f_j\circ\theta)\). If a candidate scalar limit has the corresponding mixed second and fourth moment convergence, then each finite sum in (5)–(6) converges:

\[
N_W(P_a)\to N_W(P),\qquad K_4(P_a)\to K_4(P),
\tag{12}
\]

where \(P=\sum_jw_j\Phi(f_j)\Phi(g_j)\). Centering also converges because it uses only second moments.

Now let \(A_a\) be any positive-half lattice candidates satisfying

\[
\limsup_{a\downarrow0}m_{A_a}^2\le M^2<\infty,
\qquad
\liminf_{a\downarrow0}|B(A_a,P_a)|\ge b_*.
\tag{13}
\]

Here \(b_*\ge0\) is required. A negative lower bound on an absolute value cannot be squared to give the conclusion below.

For \(M>0\), use \(M+\eta\) in (10) for sufficiently small meshes and then let \(\eta\downarrow0\). This yields

\[
\boxed{K_4(P)\ge b_*^2/M^2-N_W(P).}
\tag{14}
\]

No convergence or identification of the observables \(A_a\) was used. If the right side is positive, the limit cannot be Gaussian. Explicitly, \(K_4(P)\) is a finite linear combination of mixed fourth cumulants of real smears. At least one is nonzero, and the real polarization identity in [stress-gaussian-criterion.md](stress-gaussian-criterion.md) gives a single real Schwartz test with nonzero fourth cumulant.

If the limiting reflection bound is zero and a mixed lower bound is positive, the same estimates already contradict finite scalar fourth moments; such inputs cannot coexist. The useful stress regime here is a finite positive bound.

## 5. Local quadrupoles make the Gaussian comparison small

The plane version in [plane-os-gaussian-criterion.md](plane-os-gaussian-criterion.md) puts a small antipodal scalar pair around a fixed positive-time point \(y=(L,0,0)\), where \(L>0\) is its distance from the reflection plane, and projects it with a degree-two spherical harmonic. In point-pair notation its centered state is represented by

\[
P_s=s^{2\Delta}\int_{S^2}Y(n)
\Phi(y+sn)\Phi(y-sn)\,d\Omega(n),
\qquad 0<s<\operatorname{dist}(y,\{x_0=0\}).
\tag{15}
\]

For the target Riesz two-point function, \(\int Y=0\) removes the within-pair mean. In the cross-reflected Wick form the degree-two angular projection in each variable removes its constant and linear terms. The proved plane estimate is

\[
0\le N_W(P_s)\le C s^{4\Delta+4}
\tag{16}
\]

on any fixed interval \(0<s\le s_0\) staying below the reflection distance. The constant depends on that geometry, \(\Delta\), and the chosen angular normalization. It is not an estimate for the actual connected four-point function.

Equations (13)–(16) identify a sufficient lattice goal. For each small fixed \(s\), use smooth pair approximations of (15). Prove for the same family of actual stress candidates a bound on their reflection norms independent of the mesh and \(s\), and a mixed-response lower bound tending to at least \(c s^3\), with \(c>0\). Then

\[
K_4(P_s)\ge\frac{c^2}{M^2}s^6-Cs^{4\Delta+4}>0
\tag{17}
\]

for sufficiently small \(s\) whenever \(\Delta>1/2\). This application does not require a pre-existing radial theory, a dilation spectrum, or a separate joint distributional limit for stress.

### Required order of approximation

For fixed \(s>0\), first replace each point field in (15) by a smooth bump of radius smaller than the pair and reflection gaps. Replace the angular integral by a finite quadrature. This gives exactly (11), so first take \(a\downarrow0\) using only finite mixed smeared moments. Next refine the angular quadrature and shrink the bumps. Off-diagonal continuity on the uniformly separated reflected configurations controls the limiting Gram kernels and the Wick reference. Finally take \(s\downarrow0\).

The mixed lower bound in (13) must hold for these fixed smooth approximants with errors that disappear in the subsequent approximation limit. The scalar moment assumptions alone do not give that mixed estimate. Uniformity in \(s\) of the reflection-norm bound is equally essential. No diagonal sequence of bumps shrinking with the lattice spacing, interchange of limits, or unproved pointwise lattice convergence is implicit in (17).

For example, for approximants indexed by \(k\) at a fixed \(s\), it suffices to prove a nonnegative bound \(b_{s,k}=(c s^3-\epsilon_{s,k})_+\), where \(\epsilon_{s,k}\to0\) as \(k\to\infty\), along with the same finite constant \(M\). Apply (14) at fixed \(s,k\), then let \(k\to\infty\), and only afterwards choose small \(s\). This makes the order and sign of the approximation error explicit.

### Two directions avoid the angular limit

The simpler version in Section 6.1 of the plane criterion uses just \(e_1=(0,1,0)\) and \(e_2=(0,0,1)\):

\[
P_s^{\rm diff}=s^{2\Delta}\big[
\Phi(y+se_1)\Phi(y-se_1)
-\Phi(y+se_2)\Phi(y-se_2)\big].
\tag{18}
\]

With \(r=2L\) and \(u=(s/r)^2\), its Wick reference is exactly

\[
N_W^{\rm diff}(s)=2(s/r)^{4\Delta}
\big[1+(1+4u)^{-2\Delta}-2(1+2u)^{-2\Delta}\big]
\le16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
\tag{19}
\]

This packet is in the cubic diagonal-traceless channel without being a pure spherical harmonic. The explicit second-difference calculation suffices; no angular projection or high-spin classification is needed. At fixed smoothing radius it involves only four ordinary test functions, so (11) applies directly.

### A finite smooth witness does not require pointwise four-point regularity

For this final non-Gaussian implication, the actual point-pair limit can be avoided altogether. Let \(P_{s,k}^{\rm diff}\) be smooth finite packets approximating (18), and suppose (12)–(14) have been established for each fixed \(s,k\), with the same \(M,c>0\) and errors \(\epsilon_{s,k}\to0\) at fixed \(s\). Then

\[
K_4(P_{s,k}^{\rm diff})\ge
\frac{(c s^3-\epsilon_{s,k})_+^2}{M^2}
-N_W(P_{s,k}^{\rm diff}).
\tag{20}
\]

Only the last term needs a point-mollifier limit. Its convergence to (19) uses the Riesz two-point function on separated supports, not any regularity of the actual four-point function. Choose \(s>0\) small enough that

\[
\frac{c^2}{M^2}s^6
>16\Delta(2\Delta+1)(s/r)^{4\Delta+4}.
\]

Next choose a sufficiently large but finite \(k\). The right side of (20) is strictly positive, so this finite packet already has a nonzero connected fourth-moment combination. Polarization supplies a real smooth compactly supported test with nonzero fourth cumulant.

This argument does not take \(K_4(P_{s,k}^{\rm diff})\) to a pointwise four-point limit, assume its off-diagonal continuity, or construct a point-pair Hilbert vector. For every finite packet it still uses the required scalar second and fourth smeared moment limits and the independent mixed-response estimates. The complete original problem's smooth \(S_n\) requirement remains a separate obligation; it is not a prerequisite for this particular non-Gaussian certificate.

## 6. What remains to be proved, and failed shortcuts

The unconditional result in this note is (9)–(10) for the actual Ising state. The transfer (14) assumes the indicated scalar moment limits, and (17) additionally assumes the two substantive stress estimates. At present those estimates are not proved for a correctly normalized complete Ising stress tensor.

The quantities to control are genuinely different from ordinary stress variance. If the positive support stays a fixed physical distance from the plane, \(m_{A_a}^2\) probes two separated packets. The non-tightness theorems in [ward-bridge.md](ward-bridge.md) and [bulk-improvement.md](bulk-improvement.md) do not bound this reflection norm from below by the microscopic same-side variance. Purely local contact fluctuations can contribute to the latter and vanish in the former. Thus those obstruction results do not close this route.

Conversely, arbitrarily prescribing a finite continuum \(TT\) two-point function does not produce the mixed positive Gram matrix used in (9). A contact-renormalized insertion defined only as a formal response must be shown to come from a compatible positive form, or separately shown to give a bounded functional on the scalar pair space. Normalizing a tensor by one Ward contact or knowing its integrated charge does not establish the local fusion lower bound in (13).

Finally, the criterion does not itself select \(\Delta\), construct the full scalar limit, or prove its conformal covariance. It isolates a possible non-Gaussian consequence from two mixed stress estimates while preserving the complete problem and its fixed-model prescription.

## Proof provenance

The finite reflection, Wick Gram, and Cauchy–Schwarz arguments above are derived here directly. The continuum power comparison is connected to the independently developed [radial criterion](stress-gaussian-criterion.md) and [plane criterion](plane-os-gaussian-criterion.md); the latter uses the original continuum three-point sources listed in its own manuscript. No conclusion from a neighboring research unit is used as a premise of (1)–(14).

The exact checker [lattice_os.py](../check/lattice_os.py) enumerates all 512 configurations of a free three-by-three planar nearest-neighbor subgraph at \(\beta=\log2/2\), not at the three-dimensional critical point. For positive-side sites \(a,b,c\), it uses pair order \((ab,ac,bc)\), packet coefficients \((1,-3,1)\), and distinct probe coefficients \((1,-2,1)\). The connected projection is \(4906/562467\), and the independent probe gives the strict positive lower bound \(1029610/270546627\). All nine individual connected entries are negative. Two diagonal representations also have zero actual centered reflection norm but nonzero Wick terms exactly canceled by their fourth cumulants. This verifies centering, signs, the pair-representation qualification, and a genuinely nonsaturating Cauchy–Schwarz instance; it is not a continuum estimate. Results: [lattice_os.json](../check/lattice_os.json).
