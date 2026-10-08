# Joint vector contact field and its source response

Research date: 2026-10-08. The actual two-component elementary shape probe converges jointly to two independent Gaussian white noises at contact normalization. The convergence holds through the full mesh family in a product Hermite Hilbert space and in the strong Schwartz dual, with every mixed moment and locally uniform joint complex Laplace transforms. This closes the joint-law question left open by the separate scalar limits.

The new input is the [finite-bundle response theorem](finite-bundle-response.md), applied to all four plaquette bonds at once. It also identifies the complete source response and a Gaussian shift limit under Schwartz vector sources. The original pure displacement normalization remains non-tight, and the bulk spin-field problem is unchanged.

## Actual vector and normalization

Use the canonical straight-twist state \(\mu_\eta\) and the fixed observable from [vector-response.md](vector-response.md). At slice \(k\), let \(E_R,E_L,E_B,E_T\) be the energies of the right, left, bottom, and top bonds of its frustrated primal plaquette. Only the right bond has negative baseline coupling. With

\[
s=\sinh(2\beta_c),\qquad
q_0=\mu_\eta(e^{-2\beta_c\eta_e E_e}),\qquad
b=\frac{s}{2q_0},
\]

the exact observables are

\[
V_x(k)=b[E_R(k)+E_L(k)],\qquad
V_y(k)=b[E_B(k)-E_T(k)].
\tag{1}
\]

The elementary insertion mean \(q_0\) is common to the four directions and is fixed at the baseline state throughout this note. It is not recomputed after a source is applied.

The compensated square symmetries give, including at coincident slices,

\[
\mu_\eta V_i(k)=0,\qquad
\mu_\eta[V_i(k)V_j(l)]=\delta_{ij}C(|k-l|),
\]

\[
C(0)=\frac{s^2}{2q_0^2}>0,\qquad
C(n)\ge0,\qquad C(n)\le A_Vn^{-2}\quad(n\ge1),
\qquad
\chi=\sum_{n\in\mathbb Z}C(|n|)\in(0,\infty).
\tag{2}
\]

Here \(A_V=2K_{\rm IR}^2(s/q_0)^2\) is the existing covariance constant. The four bond energies have means making both combinations in (1) centered. Finite free approximants are centered individually before passing to this canonical identity.

For a real vector Schwartz test \(f=(f_x,f_y)\), define

\[
\mathsf Z_a^{\,i}=\sqrt a\sum_{k\in\mathbb Z}V_i(k)\delta_{ak},
\qquad
S_a(f)=\mathsf Z_a^x(f_x)+\mathsf Z_a^y(f_y),
\qquad 0<a\le1.
\tag{3}
\]

Each fixed-mesh evaluation is bounded because its coefficient sequence is absolutely summable. Write \(\|f\|_2^2=\|f_x\|_2^2+\|f_y\|_2^2\) and \(\langle f,g\rangle=\int(f_xg_x+f_yg_y)\).

## Joint limit

Let \(\mathsf W_x,\mathsf W_y\) be independent real white noises of intensity \(\chi\). Then

\[
\boxed{
(\mathsf Z_a^x,\mathsf Z_a^y)
\Longrightarrow(\mathsf W_x,\mathsf W_y)
\quad\hbox{in }\mathcal H_{-3}\times\mathcal H_{-3}
\quad\hbox{as }a\downarrow0.
}
\tag{4}
\]

The Hermite convention is
\(\|T\|_{\mathcal H_{-r}}^2=\sum_{n\ge0}(n+1)^{-2r}|T(e_n)|^2\).
The inclusion into \(\mathcal S'(\mathbb R)^2\) is continuous for its strong dual topology, so (4) is also full distribution convergence there.

For every finite family of component-labeled real Schwartz tests \((i_j,f_j)\), all mixed moments converge. In particular,

\[
\boxed{
\lim_{a\downarrow0}\mathbb E\prod_{j=1}^{2r}\mathsf Z_a^{\,i_j}(f_j)
=\sum_{\pi\ {\rm pairing}}
\prod_{\{j,k\}\in\pi}
\left[\delta_{i_ji_k}\chi\int f_jf_k\right],
}
\tag{5}
\]

and odd mixed moments tend to zero. Every finite positive moment of the product \(\mathcal H_{-3}\) norm converges as well. Their joint moment generating functions converge locally uniformly on the full complex parameter space, together with every fixed exponentially weighted mixed polynomial moment.

For the proof, (1) identifies \(S_a(f)\) exactly with the centered four-bond bundle score with coefficients

\[
d_a(k,\cdot)=b\sqrt a\,(f_x(ak),f_x(ak),f_y(ak),-f_y(ak))
\quad\hbox{in the order }(R,L,B,T).
\tag{6}
\]

All four bond orbits are distinct; their endpoints at the same slice coincide in pairs, a case explicitly covered by the bundle theorem. Its norms satisfy

\[
R_a^2:=\|d_a\|_2^2
=2b^2a\sum_k[f_x(ak)^2+f_y(ak)^2],
\qquad
\varepsilon_a:=\|d_a\|_\infty
\le b\sqrt a\max_i\|f_i\|_\infty.
\tag{7}
\]

The first expression is uniformly bounded, and the second tends to zero. By (2),

\[
\operatorname{Var}S_a(f)
=\sum_{i=x,y}\sum_{n\in\mathbb Z}C(|n|)
\left[a\sum_k f_i(ak)f_i(a(k+n))\right]
\longrightarrow\chi\|f\|_2^2.
\tag{8}
\]

For every fixed displacement the bracket converges by sampling and translation continuity. Its absolute value is bounded by the unshifted sampled square norm, independently of the displacement, so the summability of \(C\) justifies the limit. The bundle theorem now applies to every real linear combination of component-labeled evaluations. This proves their joint Gaussian law by Cramér–Wold. Independence of the two limiting components follows from that joint law and (2), not from zero cross covariance alone.

The existing [distribution-space estimate](line-distribution-limit.md) already supplies joint tightness in the product Hilbert space and uniform moments of every order of the stronger product \(\mathcal H_{-2}\) norm. Its finite Hermite-coordinate laws now identify each subsequential limit as the independent pair, proving (4) without subsequence extraction. Those same norm bounds pass all mixed and Hilbert norm moments. Uniform exponential moments for the diffuse bundle scores, followed by Hölder for a finite test family, give the complex Laplace and exponentially weighted moment statements. The detailed exact interface is recorded in [vector-energy-bundle-interface.md](../msg/vector-energy-bundle-interface.md).

## Quadratic source functional

Put \(\Psi_a(f)=\log\mu_\eta(e^{S_a(f)})\). For every fixed vector Schwartz profile and every finite \(\Lambda\),

\[
\boxed{
\sup_{\lambda\in\mathbb R,\ |\lambda|\le\Lambda}
\left|\Psi_a(\lambda f)-\frac{\chi\lambda^2}{2}\|f\|_2^2\right|
=O_{f,\Lambda}(\sqrt a).
}
\tag{9}
\]

This includes the real normalization of the joint generating functional, rather than only its second derivative. To verify the rate, the [contact covariance estimate](vector-contact-response.md) gives

\[
\left|\operatorname{Var}S_a(f)-\chi\|f\|_2^2\right|
\le a\sum_{i=x,y}
\left[2\chi\|f_i\|_2\|f_i'\|_2
+A_V(16\|f_i\|_2^2+5\|f_i'\|_2^2)\right]
\tag{10}
\]

for \(a\le1/2\). The bundle theorem bounds the additional log-moment remainder by
\(C_3(4,2B)|\lambda|^3\varepsilon_aR_a^2/6\),
eventually uniformly on \([-\Lambda,\Lambda]\), since its weighted potential tends to zero. Equations (7) and (10) prove (9). Here the four prototypes have zero longitudinal offset, so \(B=2K_{\rm IR}\) is admissible.

The limiting source functional is isotropic in its two component labels. This is the Gaussian contact response of the fixed elementary vector. It supplies neither a separated displacement correlator nor a Ward identity.

## Actual Gibbs law for a Schwartz source

At every fixed \(a>0\), the coefficients in (6) belong to \(\ell^1\). Thus

\[
\mathcal H_{a,f}(\sigma)=\sum_{k,\nu}d_a(k,\nu)E_\nu(k)
=S_a(f)
\tag{11}
\]

is a bounded continuous function on spin configurations, with uniform convergence of its local partial sums. The equality uses the fixed baseline centering in (1). Define

\[
\boxed{
\frac{d\mu_{a,f}}{d\mu_\eta}
=\exp[S_a(f)-\Psi_a(f)].
}
\tag{12}
\]

This is the unique Gibbs state for the actual coupling field

\[
\kappa_{e_\nu(k)}^{a,f}
=\beta_c\eta_{e_\nu(k)}+d_a(k,\nu),
\qquad
\kappa_e^{a,f}=\beta_c\eta_e\quad\hbox{off the four rows}.
\tag{13}
\]

Some of these couplings may have magnitude larger than \(\beta_c\). Their uniqueness here follows from an absolutely summable change of the Hamiltonian, not from critical domination.

For completeness, if a finite spin region is conditioned on its exterior, the part of the absolutely convergent sum (11) supported entirely outside that region cancels from the conditional density. Its remaining terms are precisely the changed local interaction energies in (13). Bayes' formula therefore gives the DLR specification of (13). Conversely, multiplying any Gibbs measure for (13) by the bounded positive inverse weight \(e^{-\mathcal H_{a,f}}\) and normalizing gives a Gibbs measure for the original field \(\beta_c\eta\). Its uniqueness identifies that measure with \(\mu_\eta\) and proves uniqueness of (12).

The finite free-box measures for (13) also converge to (12). Their perturbation sums converge uniformly to (11) at fixed mesh, while the baseline measures converge locally. The limiting weight is a bounded continuous function, so this passes each local tilted expectation. This construction treats a fixed absolutely summable Schwartz source. It does not construct a homogeneous enhanced-line state or assert uniqueness for every merely square-summable outward perturbation.

## Gaussian shift under the source

Under \(\mu_{a,f}\), the vector field converges to white noise with deterministic mean \(\chi f\):

\[
\boxed{
(\mathsf Z_a^x,\mathsf Z_a^y)
\Longrightarrow (\mathsf W_x+\chi f_x,\mathsf W_y+\chi f_y)
\quad\hbox{in }\mathcal H_{-3}^2.
}
\tag{14}
\]

The deterministic functions on the right act as regular distributions. For any additional vector test \(g\), the exact scalar identity is

\[
\mu_{a,f}(e^{S_a(g)})
=\exp[\Psi_a(f+g)-\Psi_a(f)]
\longrightarrow
\exp\!\left(\chi\langle f,g\rangle+\frac\chi2\|g\|_2^2\right).
\tag{15}
\]

The same identity for finite test families gives their shifted joint Gaussian law. Tightness is retained under the source: Cauchy–Schwarz bounds the tilted mass of an event by its baseline probability to the power \(1/2\), multiplied by the bounded square root of the second likelihood moment. Equation (9) bounds that moment uniformly for small meshes. The previous joint Hilbert tightness therefore applies. Higher baseline norm moments and higher likelihood moments give the corresponding uniform integrability. Thus (14) includes every mixed Schwartz moment, every finite Hilbert norm moment, and locally uniform joint complex Laplace transforms.

More generally, for two fixed real vector Schwartz profiles \(f,g\), let

\[
v_{f,g}=\chi\|f-g\|_2^2.
\]

Under \(\mu_{a,g}\), their log likelihood converges to \(N(-v_{f,g}/2,v_{f,g})\), with every polynomial moment and all real exponential moments converging. Indeed its exact expression is

\[
\log\frac{d\mu_{a,f}}{d\mu_{a,g}}
=S_a(f-g)-\Psi_a(f)+\Psi_a(g),
\tag{16}
\]

and the joint exponential convergence already established applies after weighting by the source \(g\). Hence

\[
\boxed{
\begin{aligned}
\operatorname{TV}(\mu_{a,f},\mu_{a,g})
&\longrightarrow2\Phi(\sqrt{v_{f,g}}/2)-1,\\
\mathcal A(\mu_{a,f},\mu_{a,g})
&\longrightarrow e^{-v_{f,g}/8},\\
D_\alpha(\mu_{a,f}\Vert\mu_{a,g}),\quad
D_\alpha(\mu_{a,g}\Vert\mu_{a,f})
&\longrightarrow\alpha v_{f,g}/2\quad(0<\alpha<\infty).
\end{aligned}
}
\tag{17}
\]

At \(\alpha=1\) use relative entropy; at \(v_{f,g}=0\) use the degenerate Gaussian convention. For \(\alpha\ne1\), the exact Rényi numerator is

\[
\Psi_a(\alpha f+(1-\alpha)g)
-\alpha\Psi_a(f)-(1-\alpha)\Psi_a(g).
\tag{18}
\]

Its quadratic limit gives the last line of (17), while differentiated exponential convergence gives its continuous order-one limit. Likelihood uniform integrability gives the total-variation expression. All statements concern the complete actual source-tilted Gibbs laws. They do not identify a projected slab likelihood or a Perron overlap.

## Scope and review

The joint contact law is now identified without proving the infinite-slice Markov premise discussed in [the historical joint-limit interface](../msg/vector-joint-limit.md). That premise remains a separate question. The result retains the original fixed vector normalization and does not remove its divergent contact term at the proposed displacement normalization.

The later [symmetry improvement](../msg/symmetric-bundle-response.md) uses the exact vanishing of odd vector cumulants to sharpen the real logarithmic source error in (9) to \(O(a^{2/3}[1+\log(1/a)]^{2/3})\). For nonoverlapping profiles, the separate [mixed-source comparison](../msg/separated-vector-source-response.md) gives the stronger \(O(a)\) connected logarithm at contact strength, and a controlled larger microscopic-amplitude regime. The [noncontact response theorem](../msg/vector-noncontact-response.md) treats the quadratic information that survives its explicit contact subtraction; its possible nonzero limits and full-mesh existence remain separate spectral questions.

The [functional moderate-deviation theorem](vector-moderate-deviation.md) controls the larger fluctuations \(\mathsf Z_a/\sqrt{v_a}\) when \(v_a\to\infty\) and \(\sqrt{a v_a}\log(e/a)\to0\). It proves exponential tightness in the same Hilbert space, the quadratic \(L^2\) rate, its shift under the actual stronger Schwartz source, and the complete source-law discrimination exponent. These are contact-field deviations; they do not determine the noncontact spectral scaling question.

The bundle theorem supplies the new joint probabilistic input; the [exact application derivation](../msg/vector-energy-bundle-interface.md) records the four-energy identities and distribution passage. The bounded Hamiltonian perturbation and Gaussian source-shift argument are given explicitly above. The [independent actual-file review](../msg/vector-joint-contact-review.md) passed the complete argument, including the source Gibbs state, all mixed limits, and complete-law information limits. No conclusion about non-Gaussianity or conformal covariance of the original three-dimensional bulk spin field follows from this auxiliary contact limit.

The subsequent [fused replica response](fused-vector-response.md) uses the pointwise constant length of this vector to identify its component-traced fourth cumulant at two coincident pairs as a negative covariance square. An actual two-replica observable realizes that square and has a nonnegative finite quadratic response after exact contact and discrete-gradient subtractions. This changes the observable and gives no native endpoint or four separately smeared bulk-leg conclusion.
