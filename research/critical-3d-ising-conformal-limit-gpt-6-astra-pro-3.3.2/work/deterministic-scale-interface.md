# Deterministic interface after logarithmic-scale concentration

Research date: 2026-10-07 UTC. Sequence branch, independent unit 3.3.2, batch 17. This short addendum answers root's request for the most direct remaining deterministic interface. It is a consequence and limitation record for already retained estimates, not a new long-distance Ising theorem. The microscopic model remains the prescribed critical free nearest-neighbor unit-coupling state on \(\mathbb Z^3\). Every original obligation remains **OPEN**.

The scale-germ manuscript proves concentration around deterministic scale averages. The question here is whether the actual all-ratio susceptibility inequality, DSS slice positivity and the new centered additive compression produce a tail-Cauchy estimate for those averages, the original field law, or one fixed power amplitude. They give uniform local moduli, an invertible fixed-scale compression, and bounded signed primitives. No step presently makes the required primitive increments vanish on an entire remote tail.

## 1. Exact Gaussian score and a uniform deterministic scale speed

Write \(t=\log N\ge0\), \(w_N(x)=e^{-|x|^2/(2N^2)}\), \(V_N=\langle(w_N\cdot\sigma)^2\rangle\), \(f_N=w_N/\sqrt{V_N}\), and
\[
Y_t=f_N\cdot\sigma,\quad
q_t(x)=|x|^2/N^2,\quad
k_t=\tfrac12\partial_t\log V_N,\quad
a_t(x)=q_t(x)-k_t.
\]
Then \(\partial_t f_N=a_tf_N\), \(Z_t:=Y_t'=(a_tf_N)\cdot\sigma\), and \(\langle Y_tZ_t\rangle=0\).

The actual ordered pair probability and endpoint marginal are
\[
\pi_t(x,y)=f_N(x)f_N(y)G(x-y),\qquad
\nu_t(x)=f_N(x)(Gf_N)(x).
\]
Both are probabilities. The exact pair score is
\[
\partial_t\log\pi_t(x,y)=a_t(x)+a_t(y)=Ja_t(x,y).
\tag{DI1}
\]
In particular \(k_t=\mathbb E_{\nu_t}q_t\), \(\mathbb E_{\nu_t}a_t=0\), and no continuum replacement of the lattice variance has been made.

Put
\[
\mathfrak m_t=\mathbb E_{\nu_t}a_t^2,\qquad
\mathfrak v_t=\langle Z_t^2\rangle.
\]
Positivity of \(G\) and \(2a(x)a(y)\le a(x)^2+a(y)^2\) give
\[
0\le\mathfrak v_t\le\mathfrak m_t,\qquad
\|Ja_t\|_{L^2(\pi_t)}^2=2(\mathfrak m_t+\mathfrak v_t).
\tag{DI2}
\]

The actual all-ratio bound supplies a uniform finite constant here. Indeed
\[
q_t(x)^2w_N(x)\le Cw_{\sqrt2N}(x),
\]
so covariance Cauchy–Schwarz and \(V_{\sqrt2N}/V_N\le C\) give
\[
\mathbb E_{\nu_t}q_t^2
=\frac{\sum_{x,y}q_t(x)^2w_N(x)w_N(y)G(x-y)}{V_N}
\le C\sqrt{\frac{V_{\sqrt2N}}{V_N}}\le C.
\tag{DI3}
\]
Consequently \(k_t,\mathfrak m_t,\mathfrak v_t\) and the pair-score squared norm are bounded uniformly for \(t\ge0\). These are fixed-ratio consequences of the already verified full all-ratio inequality; they are not new exponent estimates.

Differentiating the pair expectation for \(k_t\) gives two exact identities useful for a coordinate treatment:
\[
k_t'=\mathfrak m_t+\mathfrak v_t-2k_t,\qquad
a_t'(x)=-2a_t(x)-(\mathfrak m_t+\mathfrak v_t).
\tag{DI4}
\]
For the first, differentiate \(q_t\), giving \(-2k_t\), and use DI1. The two score contributions are respectively \(\mathbb E_{\nu_t}a_t^2=\mathfrak m_t\) and \(\mathbb E_{\pi_t}a_t(x)a_t(y)=\mathfrak v_t\). The second identity follows from \(a_t=q_t-k_t\). All differentiations are first on a compact interval of \(t\); Gaussian absolute summability then justifies the exact lattice derivatives.

If
\[
K_t(x,y)=\frac{f_N(y)G(x-y)}{(Gf_N)(x)},
\]
then \(K_t\) is the actual reversible endpoint Markov kernel and
\[
\partial_t\nu_t(x)=\nu_t(x)[(I+K_t)a_t](x).
\tag{DI5}
\]
This agrees with \(\mathbb E_{\nu_t}a_t=0\) after differentiation, using DI2–DI4. The endpoint-resolvent branch develops this coordinate representation separately.

## 2. What this proves for the unmixed field law

For any real Schwartz function \(\varphi\), retain the same reference normalizer and put
\[
X_t(\varphi)=V_{e^t}^{-1/2}\sum_x\varphi(e^{-t}x)\sigma_x.
\]
Its exact tangent is
\[
\dot X_t(\varphi)
=V_{e^t}^{-1/2}\sum_x
\left[-k_t\varphi(u)-u\cdot\nabla\varphi(u)\right]_{u=e^{-t}x}
\sigma_x.
\tag{DI6}
\]
The dyadic Gaussian envelope in the scale-germ proof, applied to both \(\varphi\) and \(u\cdot\nabla\varphi\), yields
\[
\sup_{t\ge0}\|\dot X_t(\varphi)\|_2
\le C_p\left(\|\varphi\|_{p,0}+
                  \|u\cdot\nabla\varphi\|_{p,0}\right),
\qquad p>3.
\tag{DI7}
\]
The same argument bounds \(X_t(\varphi)\). Thus the original common-spin coupling gives a uniform local \(L^2\) modulus and, for every fixed bounded Lipschitz cylinder \(F\),
\[
\left|\mathbb EF(X_{t+s}(\varphi_1),\ldots)
      -\mathbb EF(X_t(\varphi_1),\ldots)\right|
\le C_F|s|
\tag{DI8}
\]
whenever both times are nonnegative. This controls meshes with a logarithmic ratio tending to zero. It does not control two arbitrary times in a remote tail, whose logarithmic separation need not be small.

For a bounded \(C^1\) cylinder with bounded first derivatives, the deterministic derivative is explicitly
\[
\mathfrak d_F(t)
=\mathbb E\sum_i
\partial_iF(X_t(\varphi_1),\ldots,X_t(\varphi_r))
\,\dot X_t(\varphi_i).
\tag{DI9}
\]
It is locally the derivative of the expectation and is bounded by \(C_F\). Compact-time source differentiation and DI7 justify differentiation under expectation. The exact Cauchy question is
\[
\lim_{T\to\infty}\ 
\sup_{v\ge u\ge T}
\left|\int_u^v\mathfrak d_F(t)\,dt\right|=0.
\tag{DI10}
\]

One can state this without an unspecified test family. Choose a countable real rational linear span of a dense Schwartz family. For each resulting \(\psi\), the characteristic observable obeys
\[
\partial_t\mathbb E e^{iX_t(\psi)}
=i\,\mathbb E\!\left[\dot X_t(\psi)e^{iX_t(\psi)}\right].
\tag{DI11}
\]
Provided the corresponding field-tightness and uniform-integrability criteria are available, tail-Cauchy control of these actual complex signed primitives identifies the full normalized field law and its moments. This addendum neither re-proves nor enlarges those auxiliary criteria. Real and imaginary parts give bounded smooth cylinders covered by the same argument. Neither empirical concentration nor DI7 makes these primitives Cauchy.

## 3. What the one-half compression does and does not add

The source-pair kernel on fixed lattice labels is
\[
P((a,b),(c,d))
=\frac{-\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_d)}
       {2G(a-b)G(c-d)}.
\]
This pointwise kernel is independent of \(N\). Its operator realization \(P_t\) uses the varying measure \(\pi_t\), and the centered additive subspace and its metric also vary with \(t\). Those distinctions matter for any proposed iteration in scale.

Let \(\mathcal H_t^0\) be the closed centered additive subspace in \(L^2(\pi_t)\), let \(\Pi_t^0\) be its orthogonal projection, and define its compression
\[
Q_t=\left.\Pi_t^0P_t\Pi_t^0\right|_{\mathcal H_t^0}.
\]
The independently checked DSS argument gives
\[
0\preceq Q_t\preceq\tfrac12 I,\qquad
\|(I-Q_t)^{-1}\|\le2.
\tag{DI12}
\]
This supplies a well-posed corrector for any given forcing at one scale. It does not say that \(P_t\) preserves \(\mathcal H_t^0\), nor that correctors at different \(t\) are connected by a fixed contraction.

For the normalized Binder defect \(B_t=-\kappa_4(Y_t,Y_t,Y_t,Y_t)\), \(0\le B_t\le2\), define
\[
h_t=\Pi_t^0P_t1,\qquad u_t=(I-Q_t)^{-1}h_t.
\]
Positivity on the additive span of constants and \(\mathcal H_t^0\), followed by DI12, gives
\[
\|h_t\|_2^2\le B_t/4,\qquad \|u_t\|_2\le\sqrt{B_t}.
\tag{DI13}
\]
Indeed \(\langle1,P_t1\rangle=B_t/2\), and the restricted Cauchy–Schwarz inequality bounds \(|\langle v,P_t1\rangle|^2\) by \(B_t\|v\|^2/4\) for \(v\in\mathcal H_t^0\).

The exact Binder derivative is
\[
B_t'=4\langle Ja_t,P_t1\rangle
=4\langle Ja_t,h_t\rangle
=4\langle(I-Q_t)Ja_t,u_t\rangle.
\tag{DI14}
\]
This is an exact corrector form, not a new estimate of its signed integral. The forcing \(h_t\) is itself the unknown centered response profile. DI12 bounds the cost of solving for \(u_t\); it does not make \(h_t\), \(u_t'\), or the last pairing integrable in \(t\).

DSS also gives the local modulus
\[
|B_t'|^2
\le16B_t\,[-\kappa_4(Y_t,Y_t,Z_t,Z_t)]
\le16B_t\,\mathfrak v_t.
\tag{DI15}
\]
The last step uses \(\langle Y_tZ_t\rangle=0\):
\[
-\kappa_4(Y_t,Y_t,Z_t,Z_t)
=\mathfrak v_t-\mathbb E(Y_t^2Z_t^2)\le\mathfrak v_t.
\]
Thus \(\sqrt{B_t}\) has a uniform local Lipschitz modulus, also at any zeros by integrating the displayed differential bound. This is still a local statement. No tail integral of \(|B_t'|\) or its signed Cauchy norm has been established.

## 4. An exact long-window cancellation already follows from the native MGF

For the single reference Gaussian, let \(M_t(z)=\mathbb E e^{zY_t}\), \(z>0\). The exact original pair-Palm flow is
\[
\partial_t\log M_t(z)=-z^2\mathfrak C_t(z),\qquad
\mathfrak C_t(z)=
\operatorname{Cov}_{\Pi_{e^t,z}}\!\left(a_t(U),\,1-K_U^{-1}\right),
\tag{DI16}
\]
with the full even spectator law, every occurrence, and the original unwired root component. This is the retained equation, not a new current mixing estimate.

Variance-one Gaussian domination and symmetry give
\[
0\le\log M_t(z)\le z^2/2.
\]
Therefore the actual signed covariance has a uniformly bounded primitive:
\[
\left|\int_u^v\mathfrak C_t(z)\,dt\right|\le\tfrac12,\qquad
\left|\frac1T\int_u^{u+T}\mathfrak C_t(z)\,dt\right|
\le\frac1{2T}.
\tag{DI17}
\]
This cancellation is uniform in the starting scale and positive \(z\). It is a direct consequence of the known bounded MGF range. It is not a decay estimate for \(\mathfrak C_t(z)\) and must not be counted as proof of a Cauchy primitive.

The required improvement is precisely
\[
\lim_{T\to\infty}\sup_{v\ge u\ge T}
\left|\int_u^v\mathfrak C_t(z)\,dt\right|=0
\tag{DI18}
\]
for a determining set of \(z\), with the appropriate uniformity for any stronger law statement. This would settle only the reference Gaussian family unless the analogous unmixed multi-test information in DI10–DI11 is supplied.

Likewise, if \(m_F(t)=\mathbb EF_t\) is bounded by \(M\), its deterministic logarithmic averages satisfy, for \(a\ge0\), \(a+s\ge0\), and \(T>0\),
\[
\left|\frac1T\int_{a+s}^{a+s+T}m_F(t)\,dt
      -\frac1T\int_a^{a+T}m_F(t)\,dt\right|
\le\frac{2M|s|}{T},
\tag{DI19}
\]
and changing \(T\) to \(S>0\) changes the average by at most
\(2M|S-T|/\max\{S,T\}\). These endpoint bounds explain local stability of long averages. They do not compare \(T\) and a much larger \(S\) with a vanishing error. They are ordinary integral identities, not an Ising mixing theorem or spatial dilation invariance of a limiting field.

## 5. The separate fixed-power signed primitive

For a candidate \(\kappa=3-\Delta\in(2,5/2)\), define the actual logarithmic amplitude
\[
A_\kappa(t)=\tfrac12\log V_{e^t}-\kappa t.
\]
Then
\[
A_\kappa(v)-A_\kappa(u)
=\int_u^v(k_t-\kappa)\,dt.
\tag{DI20}
\]
A fixed finite nonzero power amplitude is equivalent to
\[
\lim_{T\to\infty}\sup_{v\ge u\ge T}
\left|\int_u^v(k_t-\kappa)\,dt\right|=0
\tag{DI21}
\]
for one proved \(\kappa\) in the required interval. This is the actual signed primitive from the retained amplitude work. If it converges to \(A_\infty\), choosing the fixed constant \(c=e^{-A_\infty}\) matches the reference variance normalization asymptotically. Existence of \(\kappa\) is part of the missing assertion.

The all-ratio susceptibility bound gives, for \(v\ge u\),
\[
\frac{V_{e^v}}{V_{e^u}}\le C e^{5(v-u)},\qquad
A_\kappa(v)-A_\kappa(u)
\le(5/2-\kappa)(v-u)+\tfrac12\log C.
\tag{DI22}
\]
This controls allowable growth. It has no remote-tail factor tending to zero. DSS and DI12 concern fourth-cumulant response under the source-pair law; no established identity turns their bounded corrector into DI21.

The most direct remaining work is therefore to estimate the actual signed drift in DI18 or the determining-family drift in DI10–DI11, and separately the amplitude drift in DI21. A proof could use cancellation rather than absolute integrability. No new comparison model or general counterexample is needed to identify these missing quantities. The estimates above have not closed them.

## 6. A uniform bound for the actual polarized response

There is a further useful bound specific to the original Gaussian scale path. It controls the polarized operator exposed in the endpoint supplement; it still supplies no decay in \(t\).

At one fixed \(t\), write \(f=f_N\), \(q=q_t\), \(X=Y_t\), \(X'=Z_t\), and
\[
S=M_{qf},\qquad X'=S-k_tX.
\]
The first source \(qf\) is nonnegative. For an endpoint probe \(r\), put \(Y_r=M_{fr}\). On finite probes the DSS slice with the two fixed nonnegative sources \(qf,qf\) gives
\[
\mathbb E[S^2Y_r^2]
\le \operatorname{Var}(S)\operatorname{Var}(Y_r)
       +2\operatorname{Cov}(S,Y_r)^2
\le3\operatorname{Var}(S)\operatorname{Var}(Y_r).
\]
The same inequality with the two fixed sources \(f,f\) gives
\(\mathbb E[X^2Y_r^2]\le3\operatorname{Var}(Y_r)\). Consequently
\[
\begin{aligned}
\mathbb E[(X')^2Y_r^2]
&\le2\mathbb E[S^2Y_r^2]+2k_t^2\mathbb E[X^2Y_r^2]\\
&\le6[\operatorname{Var}(S)+k_t^2]\operatorname{Var}(Y_r).
\end{aligned}
\tag{DI23}
\]
Here \(\operatorname{Var}(S)=\mathbb E_{\pi_t}[q(U)q(V)]
\le\mathbb E_{\nu_t}q^2\), and \(k_t^2\le\mathbb E_{\nu_t}q^2\). Thus DI3 bounds the coefficient in DI23 by one constant for all \(t\ge0\). The proof uses a positive-source slice for \(qf\); it never treats the signed tangent source \(a_tf\) as nonnegative.

For completeness, all domains can be completed in the physical endpoint norm. DI2's general version gives
\[
\operatorname{Var}(Y_r)=\langle r,K_tr\rangle_{\nu_t}
\le\|r\|_{L^2(\nu_t)}^2.
\]
Therefore finite endpoint truncations define \(Y_r\) in the original spin \(L^2\) for every \(r\in L^2(\nu_t)\). At each fixed scale, \(f,qf,a_tf\) all belong to \(\ell^1\), so \(X,S,X'\) are bounded random variables. Multiplication by any of them is continuous on this spin \(L^2\). This first defines the mixed bilinear forms on the complete endpoint space, with possibly scale-dependent elementary bounds. Inequality DI23 then improves the tangent-square form to a bound uniform in scale.

The underlying infinite-state inequalities are obtained first for finite probes and finitely truncated sources on genuine finite free graphs, then by free exhaustion and removal of the source cutoff at fixed \(N\). The coefficients keep the original full \(V_N^{-1/2}\). At a cutoff, the unnormalized variance factors are retained in DSS, so no finite-box or cutoff variance is declared to be one. All products have fixed-scale absolute \(\ell^1\) bounds; only after these limits are the uniform estimates from DI3 used.

Define the actual symmetric operators \(\mathsf W_t,\mathsf C_t\) by
\[
\langle r,\mathsf W_ts\rangle_{\nu_t}
=\mathbb E[X^2Y_rY_s],\qquad
\langle r,\mathsf C_ts\rangle_{\nu_t}
=\mathbb E[XX'Y_rY_s].
\]
The first is the squared-field operator in the endpoint supplement; the second is its polarized response. Ordinary Cauchy–Schwarz, grouping \(XY_r\) with \(X'Y_s\), and DI23 imply
\[
|\langle r,\mathsf C_ts\rangle_{\nu_t}|^2
\le C\langle r,\mathsf W_tr\rangle_{\nu_t}
       \langle s,K_ts\rangle_{\nu_t}
\le C\langle r,\mathsf W_tr\rangle_{\nu_t}\|s\|_{\nu_t}^2.
\]
Symmetry and the dual characterization of a Hilbert norm therefore give
\[
\boxed{
\|\mathsf C_tr\|_{\nu_t}^2
\le C\langle r,\mathsf W_tr\rangle_{\nu_t},
\qquad
\sup_{t\ge0}\|\mathsf C_t\|_{L^2(\nu_t)\to L^2(\nu_t)}\le C.
}
\tag{DI24}
\]
The second bound also uses the already proved \(\mathsf W_t\preceq3I\). No positivity or sign is assigned to \(\mathsf C_t\).

In the endpoint supplement, the actual endpoint corrector \(v_t\) satisfies
\[
\|v_t\|_{\nu_t}^2+
\langle v_t,\mathsf W_tv_t\rangle_{\nu_t}
\le\delta_t(1-\delta_t),\qquad \delta_t=B_t/2.
\]
Only the static energy identity ER20–ER21 is used here. DI24 gives the additional native estimate
\[
\boxed{
\|\mathsf C_tv_t\|_{\nu_t}^2
\le C\delta_t(1-\delta_t).
}
\tag{DI25}
\]
This controls the polarized term at the actual corrector without changing its normalization or endpoint law. If a branch had \(\delta_t\to0\), this particular term would vanish in its current endpoint norm; such a branch is not proved.

The estimate is uniform, rather than integrable over logarithmic scales. It also does not control the unbounded endpoint multiplication by \(a_t\) in every operator derivative, nor identify all \(L^2(\nu_t)\) spaces by one fixed metric. Thus it does not justify operator-norm differentiation of the entire resolvent path, and does not resolve any tail-Cauchy criterion above.

## 7. Source and verification scope

The actual all-ratio estimate, real Schwartz envelope and continuum source differentiation use the source record of batch17-sequence-scale-germ.md, including the freshly checked small-Fourier-domain repair in retained review-variance-density-envelope.md §3. The complete retained gaussian-amplitude-record.md and pair-palm-signed-flow.md were read. The DSS compression and all constants were independently reconstructed in batch17-sequence-review-native-dipole-translation.md; the primary DSS proof-reading scope is recorded there.

DI4–DI5 were derived directly from the exact Gaussian pair probability and communicated to the endpoint branch. DI6–DI11 state the actual characteristic-functional drift without inserting a conjectured source-position mixing theorem. DI23–DI25 use the same fully checked DSS slice, the native Gaussian estimate DI3, and the endpoint supplement's static ER20–ER21 energy identity. They were independently reconstructed by root and the endpoint branch before adoption. The endpoint derivative discussion is not a premise of this polarized bound.

The initial consequence record through DI22 is preserved byte-for-byte as batch17-sequence-deterministic-interface-before-polarized-bound.md, SHA256 a655b39c46b95eee73bcff2f682305e5f083af67b53c13d4773bc5824f7be289. The local moduli, bounded-primitive consequence, and fixed-scale resolvent are explicitly presented as interfaces to retained results. The added polarized bound is a uniform actual-state estimate, not a tail-Cauchy estimate.

No mathematical program was used. The manuscript was written analytically; any Python use is limited to metadata and source hashes. Existing repository files and other unit files remain read-only.
