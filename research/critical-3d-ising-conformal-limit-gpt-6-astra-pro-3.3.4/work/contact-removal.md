# Pair contact, connected density, and regular covariance

Date: 2026-10-07, sixth research batch. Scope: the actual block-variance normalized tangent class of the prescribed critical free, zero-field, nearest-neighbor Ising model on \(\mathbb Z^3\). The fixed-power full conformal limit is still open.

The peer [coordinate-cone manuscript](../../critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/axial-cone-tangent-rotation.md), §4, at commit 3697dfc93bba9aa679522cf7c0ab0f71cb6f657c identifies a useful all-order pair-contact decomposition. Sections 1–4 below reconstruct that statement from the finite switching identity, with explicit measure and cumulant arguments. Sections 5–6 give an additional direct positivity theorem for the regular covariance, using only one coordinate reflection. None of these arguments assumes the peer's rotation theorem, an exponent, or a unique field limit.

The established inputs from this unit are [Schwinger measures](schwinger-measure.md), [smooth two-point kernels](tangent-constraint.md), [moment transfer](moment-transfer.md), and coordinate reflection positivity from [regularity transfer](regularity-transfer.md). For \(P\in\mathcal K\), write
\[
 \mathsf S_{2,P}(dx\,dy)=dx\,[c_P\delta_0(d(y-x))+k_P(y-x)\,dy].
 \tag{0.1}
\]
Here \(c_P\ge0\), \(k_P\ge0\), \(k_P\in L^1_{\rm loc}\), and \(k_P\) is smooth away from zero. The separated even moment densities \(s_{n,P}\) are already known, initially only almost everywhere, with Wick domination by \(k_P\).

## 1. A finite labelled recursion

In any finite zero-field ferromagnetic Ising graph, for an even number \(n\ge2\) of labelled marks,
\[
 0\le S_n(x_1,\ldots,x_n)
       -G(x_1,x_2)S_{n-2}(x_3,\ldots,x_n)
 \le\sum_{j=3}^nG(x_1,x_j)
                  S_{n-2}(\mathbf x_{\widehat{1j}}).
 \tag{1.1}
\]
For distinct marks this has a short direct current proof. Put \(A=\{x_1,\ldots,x_n\}\). In a current with sources \(A\), the connected component of \(x_1\) contains another source. Adding a sourceless current preserves that fact. Consequently
\[
 1\le\sum_{j=2}^n\mathbf1\{x_1\leftrightarrow x_j
                                  \text{ in }\mathbf n_1+\mathbf n_2\}.
\]
The finite switching identity gives
\[
 S_n\,\mathbb P^{A,\varnothing}(x_1\leftrightarrow x_j)
       =G(x_1,x_j)S_{n-2}(\mathbf x_{\widehat{1j}}).
 \tag{1.2}
\]
Each probability is at most one, proving the lower inequality in (1.1); their sum is at least one, proving its upper inequality. Equivalently the lower inequality is GKS and the upper is the one-mark pairing recursion. One can first take all couplings positive and the graph connected, to make the division underlying (1.2) harmless, then pass to arbitrary nonnegative couplings by continuity.

Repeated marks are not deleted from the labelled inequality. Attach a different leaf to each marked parent, all with coupling \(K\), apply the distinct-mark formula, and let \(K\to\infty\). The original graph marginal is unchanged, since every unsampled leaf sums to the constant \(2\cosh K\). All marked correlations converge to the parent correlations. This proves (1.1) including repetitions and disconnected graphs. It does not modify the target model.

The switching identity used here is the general finite identity in Aizenman–Duminil-Copin, [arXiv:1912.07973v4, §3, (3.7)](https://arxiv.org/html/1912.07973v4#S3); its use here is dimension independent. The proof above supplies the particular recursion rather than relying on a four-dimensional scaling result.

## 2. Restriction to a collision diagonal

Fix one actual field-law subsequence. Positive lattice moment measures and their Wick products converge to the Schwinger measures of its limit, as proved in schwinger-measure.md. Every product in (1.1) uses disjoint sets of coordinate labels, so this passage gives a genuine measure inequality:
\[
 0\le \mathsf S_n-\mathsf S_2^{12}\otimes\mathsf S_{n-2}^{\widehat{12}}
 \le\sum_{j=3}^n
      \mathsf S_2^{1j}\otimes\mathsf S_{n-2}^{\widehat{1j}}.
 \tag{2.1}
\]
The superscript indicates the labels, not a multiplication of distributions in shared variables. Subscripts \(P\) are suppressed within the proof.

Let \(D_{12}=\{x_1=x_2\}\). The right side of (2.1) has zero mass on \(D_{12}\). Indeed, expand a Wick upper bound for its \(\mathsf S_{n-2}\) factor. In each resulting pairing, labels 1 and 2 lie in different covariance factors. Each covariance measure has a free Lebesgue anchor: even its singular part is \(c\,dx_i\,\delta_{x_i}(dx_j)\). Equality of the two independent anchors has zero product Lebesgue measure. The regular pieces also have zero mass there. This argument applies on every compact set and is unaffected by contacts involving other labels.

Restricting both positive measures in (2.1) to \(D_{12}\), and using \(\mathsf S_2|_{D_{12}}=c\delta_{12}\), proves
\[
 \boxed{\mathsf S_n|_{D_{12}}
      =c\,\delta_{12}\otimes
               \mathsf S_{n-2}^{\widehat{12}}.}
 \tag{2.2}
\]
This is a restriction after the continuum measure limit. No passage of an indicator of a lattice diagonal through weak convergence is used.

Wick domination also gives zero mass on every triple collision \(x_i=x_j=x_k\): in any pairing at least two independent covariance anchors would have to coincide. Similarly there is no collision stratum other than disjoint pair collisions. Intersections of disjoint pair diagonals do have mass and must be retained.

## 3. The full contact expansion

For even \(n\), let \(s_n\) denote the Lebesgue density of \(\mathsf S_n\) on the full separated configuration space, extended arbitrarily on its null complement. Put \(s_0=1\); odd densities are zero. Wick domination gives, on the entire space almost everywhere,
\[
 0\le s_{2m}(\mathbf x)
 \le w_{2m}[k](\mathbf x)
 :=\sum_{\pi\in\operatorname{Pair}(2m)}
                       \prod_{\{i,j\}\in\pi}k(x_i-x_j).
 \tag{3.1}
\]
The right side is locally integrable: its factors use disjoint pairs of variables. It has polynomial mass growth from the corresponding covariance bounds, so \(s_n\,d\mathbf x\) is tempered.

A partial pairing \(\pi\) is any collection of disjoint labelled pairs, including the empty collection. Write \(R_\pi\) for the remaining labels. With \(\delta_\pi=\bigotimes_{\{i,j\}\in\pi}\delta_{ij}\), one has
\[
 \boxed{\mathsf S_n
   =\sum_{\pi\text{ partial pairing}}
       c^{|\pi|}\,\delta_\pi\otimes
                     [s_{|R_\pi|}(\mathbf x_{R_\pi})\,d\mathbf x_{R_\pi}].}
 \tag{3.2}
\]
To verify that this sum neither omits nor double counts mass, partition configuration space by its exact equality relation. Triple or larger blocks have zero mass. On the stratum with exactly the disjoint pair blocks \(\pi\), apply (2.2) once for each pair. The residual moment measure is restricted to separated remaining points and hence is \(s_{|R_\pi|}\). The Lebesgue anchors of the pairs have zero probability of hitting one another or a remaining coordinate. The term indexed by \(\pi\) is thus concentrated on this exact stratum, modulo a null set. Terms with a proper subpairing have regular densities in the extra pair variables and charge that stratum by zero. This proves (3.2) on every stratum and hence as a measure identity.

For \(n=4\), (3.2) reproduces the six \(c\delta_{ij}k_{kl}\) and three \(c^2\delta_{ij}\delta_{kl}\) terms already established in this unit. For every higher order it similarly fixes every singular coefficient; there is no independent higher contact counterterm.

## 4. All higher connected functions are globally absolutely continuous

For a finite real Schwartz family \(f_1,\ldots,f_N\), define the regular moment generating series from \(s_n\), denoted \(Z_0(z_1,\ldots,z_N)\). Inequality (3.1), applied to a positive Schwartz envelope, gives Gaussian-order even moment bounds. The series converges absolutely on every finite-dimensional complex compact set. Equation (3.2) is precisely the coefficient identity
\[
 Z_P(\mathbf z)
  =\exp\!\left(\frac c2\sum_{i,j}z_i z_j\langle f_i,f_j\rangle_{L^2}\right)
                    Z_0(\mathbf z).
 \tag{4.1}
\]
It is enough to read this as a formal power series, but the moment bounds also make it an identity of entire functions.

Since \(Z_P(0)=Z_0(0)=1\), their logarithms are defined near zero. The quadratic exponential contributes only to the second cumulant. Hence for every \(n\ge3\) the full connected distribution equals the connected distribution computed from the regular moments:
\[
 \mathsf U_{n,P}=u_{n,P}(\mathbf x)\,d\mathbf x,
\]
\[
 u_{n,P}(\mathbf x)=
 \sum_{\rho\in\operatorname{Part}(n)}
       (|\rho|-1)!(-1)^{|\rho|-1}
       \prod_{B\in\rho}s_{|B|,P}(\mathbf x_B).
 \tag{4.2}
\]
All products again involve disjoint label sets. They are locally integrable, and locally bounded at separated configurations. Consequently
\[
 \boxed{\mathsf U_{n,P}\text{ is globally absolutely continuous for }n\ge3,
 \quad u_{n,P}\in L^1_{\rm loc}
            \cap L^\infty_{\rm loc}(\operatorname{Conf}_n).}
 \tag{4.3}
\]
Odd terms vanish. Formula (4.3) asserts no alternating sign for \(n\ge6\), and no positive-semidefinite quadratic kernel for \(-\mathsf U_4\). Its fourth-order instance agrees with the stronger positive \(q_4=-u_4\) statement already proved by a quantitative near-collision budget.

The regular functional in (4.1) is not at this point asserted to be an ordinary probability law. Algebraic removal of a Gaussian factor does not by itself prove positive definiteness of the remaining characteristic functional. The next section proves that positivity at the level of the covariance can, however, be recovered directly.

## 5. Positivity of the regular covariance

**Theorem 5.1.** For every \(P\in\mathcal K\), the regular covariance \(k_P(z)\,dz\) is a positive-definite tempered distribution:
\[
 \boxed{\int_{\mathbb R^3\times\mathbb R^3}
       \overline{f(x)}\,k_P(y-x)\,f(y)\,dx\,dy\ge0
       \qquad(f\in\mathcal S(\mathbb R^3;\mathbb C)).}
 \tag{5.1}
\]
In particular \(0\le c_P\langle f,f\rangle_{L^2}
\le \mathsf S_{2,P}(\overline f,f)\) as quadratic forms. This is stronger than merely knowing the positive measure \(k_P\,dz\), which alone does not imply (5.1).

The proof uses one coordinate plane, taken to be \(t=0\), with \(x=(t,y)\), \(y\in\mathbb R^2\).

### 5.1 Linear reflection space and its semigroup

Take the linear span of \(\Phi(f)\) for smooth tests compactly supported in \(t>0\), with reflection form
\[
 (F,G)_\theta=\mathbb E[(\Theta F)G].
\]
After quotienting its null space and completing, this is a Hilbert space. Transverse translations are commuting unitaries \(U_y\). Forward time translations \(T_t\), initially on the dense smeared span, form symmetric contractions.

For clarity, contraction follows without a spectral or Euclidean-invariance assumption. For any such smeared vector \(F\), put
\[
 a(t)=\|\tau_tF\|_\theta^2.
\]
Reflection Cauchy–Schwarz and stationarity give
\[
 a(t)^2\le a(0)a(2t),\qquad
 0\le a(t)\le\mathbb E|F|^2.
\]
Iterating the first inequality \(r\) times and using the second gives
\[
 a(t)\le a(0)^{1-2^{-r}}
                    (\mathbb E|F|^2)^{2^{-r}}.
\]
For \(a(0)>0\), let \(r\to\infty\); when \(a(0)=0\), the first inequality gives \(a(t)=0\) immediately. Thus \(a(t)\le a(0)\), which also proves null descent. Symmetry follows from reflecting the translated test. The semigroup law and \(T_t=T_{t/2}^2\) give positivity of each \(T_t\).

Moment continuity under test translations gives strong continuity on the dense span, and contractions extend it to the completion. Thus \(T_t=e^{-tH}\), \(H\ge0\); it commutes with both transverse unitary groups. The spectral theorem gives a joint spectral measure for \(H,P_1,P_2\). This construction concerns the linear reflection space only; no high-order reconstruction is required.

### 5.2 A point vector with a positive reflection gap

Fix \(\epsilon>0\), and approximate a point insertion at \((\epsilon/2,0)\) by real nonnegative radial unit mollifiers of radius \(\delta<\epsilon/8\). Their reflection inner products sample the covariance at separations near \((\epsilon,0)\). There are no covariance contacts there. Continuity of \(k_P\) at nonzero separation shows that these smeared vectors are Cauchy in the reflection norm. Write their limit as \(v_\epsilon\). Then
\[
 \|v_\epsilon\|^2=k_P(\epsilon,0),\qquad
 (v_\epsilon,T_tU_yv_\epsilon)
                  =k_P(\epsilon+t,y),\quad t\ge0.
 \tag{5.2}
\]
These are Hilbert-space vectors defined by reflected limits; no ordinary point random variable is introduced. The limit is zero if its reflected norm vanishes.

The joint spectral measure of \(v_\epsilon\) is a finite positive measure \(\nu_\epsilon\) on \([0,\infty)\times\mathbb R^2\), of total mass \(k_P(\epsilon,0)\), with
\[
 k_P(\epsilon+t,y)=
        \int e^{-tE+ip\cdot y}\,d\nu_\epsilon(E,p).
 \tag{5.3}
\]
Only real \(y\) and \(t\ge0\) are needed.

### 5.3 A family of ordinary positive-definite kernels

Define
\[
 k_{P,\epsilon}(t,y):=k_P(\epsilon+|t|,y).
 \tag{5.4}
\]
Equation (5.3) extends it to all real \(t\) as
\[
 k_{P,\epsilon}(t,y)=
          \int e^{-E|t|+ip\cdot y}\,d\nu_\epsilon(E,p).
 \tag{5.5}
\]
For \(E>0\),
\[
 e^{-E|t|}
    =\int_{\mathbb R}e^{i\omega t}
             \frac{E}{\pi(E^2+\omega^2)}\,d\omega;
\]
for \(E=0\) it is the Fourier transform of \(\delta_0\). Thus every integrand in (5.5) is an ordinary positive-definite function of \((t,y)\). Its positive finite mixture \(k_{P,\epsilon}\) has the same property.

### 5.4 Removing the reflection gap without adding a contact

It remains to show \(k_{P,\epsilon}\to k_P\) as tempered distributions, rather than allowing a new time-plane measure in the limit. Coordinate reflection symmetry gives \(k_P(-t,y)=k_P(t,y)\). Away from \(t=0\), ordinary local \(L^1\) translation continuity proves convergence. Near that plane, for a compact transverse box \(B_R\), positivity and local integrability give, when \(0<\epsilon<\eta\),
\[
 \int_{|t|<\eta,\ y\in B_R}
      k_{P,\epsilon}(t,y)\,dt\,dy
 \le 2\int_{0<t<2\eta,\ y\in B_R}k_P(t,y)\,dt\,dy
             \longrightarrow0\quad(\eta\downarrow0).
 \tag{5.6}
\]
The same conclusion holds for \(k_P\) itself. No integrability is inferred from the rough \(r^{-3}\) majorant; (5.6) uses the already proved actual \(L^1_{\rm loc}\) property.

These estimates prove local \(L^1\) convergence, including neighborhoods of the spatial origin. The common large-distance envelope from two-point-kernel.md is \(k_P(z)\le C/|z|\) for \(|z|\ge1\), with norm-equivalent constants. Since \(|(\epsilon+|t|,y)|\ge|(t,y)|\), it also bounds \(k_{P,\epsilon}\) outside a fixed ball. Weighted tail integration now upgrades convergence to \(\mathcal S'\).

For every fixed Schwartz \(f\), the convolution test \(\overline f*\check f\) is Schwartz. Passing its nonnegative covariance value for \(k_{P,\epsilon}\) to the limit proves (5.1). This also proves that there is no extra \(t=0\) singular measure generated by the extension. \(\square\)

## 6. Reflection positivity after algebraic contact removal

This is the polynomial counterpart of the contact expansion, and is useful even without ordinary positivity of the whole regular hierarchy.

Let \(L\) be the full moment functional and \(L_0\) the regular one from (3.2). For a polynomial in smeared fields define the finite triangular operator
\[
 \mathcal W_c
   =\exp\!\left[-\frac c2
       \sum_{i,j}\langle f_i,f_j\rangle_{L^2}
                  \frac{\partial^2}{\partial X_i\partial X_j}\right].
 \tag{6.1}
\]
The series terminates on each polynomial, so no operator-domain or convergence claim is involved. Formula (4.1), first checked on formal exponential vectors and then by coefficient extraction, gives \(L_0(P)=L(\mathcal W_cP)\).

If \(P,Q\) use strictly positive-half-space tests, their reflected and unreflected supports have no cross \(L^2\) contact. Hence
\[
 \mathcal W_c[(\Theta P)Q]
                =(\Theta\mathcal W_cP)(\mathcal W_cQ),
\]
\[
 \boxed{L_0((\Theta P)Q)
       =L((\Theta\mathcal W_cP)(\mathcal W_cQ)).}
 \tag{6.2}
\]
The operator is triangular, invertible on polynomials, and commutes with spatial translations and the permitted reflections whenever they preserve the indicated tests. It induces a unitary map from the regular polynomial reflection completion onto the full one. In particular the regular hierarchy is polynomial reflection positive. It shares the forward translation and transverse unitary representation through that map.

Unlike (5.1), statement (6.2) concerns a reflected product with separated half supports. It does not prove \(L_0(\overline P P)\ge0\) for arbitrary unreflected polynomials whose supports overlap. Thus neither (4.1), (5.1), nor (6.2) asserts an independent decomposition \(\Phi=\sqrt c\,W+Y\) with an ordinary random field \(Y\). Such a claim requires an additional positive-definiteness argument for all degrees. It is not needed for the present conclusions.

## 7. What this changes and what it leaves open

The moment hierarchy has only Gaussian pair contacts, and every connected distribution of order at least three has a globally locally integrable density. In particular a non-Gaussian signal cannot be hidden in a higher-order singular contact. The fourth-defect detector from reflection-deficit.md gives an actual non-Gaussianity reduction; compact-detector.md further localizes it using separately audited analyticity. Neither detector's strict lattice limsup or liminf has been proved.

The regular two-point distribution can now be used as an honest Gaussian comparison covariance, if desired. Its positive definiteness has been proved here rather than assumed when subtracting \(c\delta_0\). This changes the earlier conservative scope statement in schwinger-measure.md; it does not remove \(c\), establish a law for the full regular hierarchy, or determine any critical exponent.

If a separate proof supplies analytic or smooth separated representatives for the regular \(s_n\), (3.2) retains exactly the same contact coefficients and (4.2) gives the corresponding regularity for every connected kernel away from collisions. This note itself supplies the all-order contact and positivity argument, independently of that further regularity theorem.

## Source and verification boundary

- Peer method provenance: axial-cone-tangent-rotation.md, §4, at the fixed commit cited above. The pair-contact and reflection-space claims are reconstructed here; this is not an independent claim of literature priority.
- Primary finite input: Aizenman–Duminil-Copin, arXiv:1912.07973v4, (3.7), read 2026-10-07. Equations (1.1)–(1.2) are derived above. No high-dimensional conclusion is imported.
- Actual continuum inputs are the linked proofs in this unit, including all-moment uniform integrability, positive Schwinger measures, coordinate reflection positivity, smooth separated \(k_P\), local integrability, and the large-distance envelope.
- The semigroup and spectral argument in §5 is explicit. It requires neither a radial kernel, a full spectral cone, the external operator-valued Hankel theorem, nor a continuum boundary trace.
- The complete argument passed [independent review](review-contact-removal.md), including the exact contact strata, regular covariance positivity, gap removal, and the scope of polynomial reflection positivity.
