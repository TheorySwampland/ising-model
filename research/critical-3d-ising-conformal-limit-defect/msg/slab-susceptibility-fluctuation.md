# Averaged susceptibility fluctuation on a complete slab

Research date: 2026-10-08. This note extends the [complete-plane fluctuation estimate](plane-susceptibility-fluctuation.md) to the actual complete physical slab. At fixed slab thickness, the conditional susceptibility still has \(L^2\) fluctuation \(O(\sqrt N[1+\log(2N)]^{3/2})\). The bound remains subextensive when the half-thickness is \(o(\log N)\), and the known outgoing mixed-source Rényi bound transports the normalized susceptibility at fixed admissible amplitude differences.

The extension compares an actual boundary conditional variance with the same function under a shorter reflected physical source. Its density cost depends on slab thickness. All factorization is used at finite transverse width, before a finite-observation passage to the actual complete slab. No logarithmic uniform-endpoint entropy conclusion is drawn.

## Statement and constant

Use the actual finite source and physical slab notation of [tilted-slab-response.md](../work/tilted-slab-response.md):

\[
B_N=\sum_{i=-N}^{N}E_i,\qquad
E_i=2\beta X_i,\qquad
d\mu_{N,u}=\frac{e^{uB_N}}{\mu_0(e^{uB_N})}\,d\mu_0,
\qquad 0\le u\le1,
\]

\[
N\in\mathbb Z_{\ge1},\qquad h\in\mathbb Z_{\ge0},\qquad h<N,\qquad n=N-h,\qquad
\mathscr S_h=\sigma(\sigma_x:|x_z|\le h),\qquad
P_{N,h,u}=\mu_{N,u}|_{\mathscr S_h}.
\tag{1}
\]

The baseline \(\mu_0\) is the established straight defect state. Let

\[
U_{N,h,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr S_h),
\qquad
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N.
\tag{2}
\]

Keep \(q,b,\rho\) and \(T_n\) from [the plane theorem](plane-susceptibility-fluctuation.md#statement). Let \(F_{N,h}=\widehat W_{N,h}\) be the accepted uniform finite-width Fisher constant from [the refinement in tilted-slab-response.md](../work/tilted-slab-response.md#uniform-finite-width-refinement). Explicitly, put

\[
d_*=8\beta^2K^2,\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right),\qquad
M_*=48e^{1/16}(2\beta/\rho)^4,\qquad
C_B^*=\sqrt{d_*e^{d_*}M_*},
\]

\[
F_{N,h}=
\begin{cases}
C_E(2h+1)+4d_*[1+\log(N+h)+\log(2n)]+2C_B^*h,
&0\le h\le N/2,\\
C_E(2N+1),&N/2<h<N.
\end{cases}
\tag{3}
\]

Thus \(I_{N,h}(u)\le F_{N,h}=O_{\beta,K}(h+\log(2N))\), uniformly at finite transverse width and canonically. Define

\[
p_N=2\lceil\log(2N)\rceil+4,\qquad
\vartheta_N=\frac{p_N-4}{2(p_N-2)},\qquad
\mathcal W_N=
\left([2e^{1/16}p_N!]^{1/p_N}
\frac{2\beta\sqrt{2N+1}}{\rho}\right)^2,
\]

\[
J_{N,h}=F_{N,h}^{\vartheta_N}\mathcal W_N^{1-\vartheta_N},
\qquad
T_{N,h}^{\rm slab}=e^{4\beta h}T_{N-h}+F_{N,h}+J_{N,h}.
\tag{4}
\]

Then the actual complete-slab susceptibility satisfies

\[
\boxed{\quad
\|U_{N,h,u}-\mathcal V_{N,u}\|_{L^2(P_{N,h,u})}
\le T_{N,h}^{\rm slab},
\qquad
\|U_{N,h,u}-P_{N,h,u}U_{N,h,u}\|_2
\le T_{N,h}^{\rm slab}.
\quad}
\tag{5}
\]

The same bound holds for conditioning on any finite set of observed slab spins. It is uniform in \(u\), source length, and transverse width. In particular,

\[
T_{N,h}^{\rm slab}
=O_{\beta,K}\!\left(
e^{4\beta h}\sqrt{N-h}[1+\log(2(N-h))]^{3/2}
+h+\log(2N)
+\sqrt{N[h+\log(2N)]}[1+\log(2N)]
\right).
\tag{6}
\]

For fixed \(h\), this is \(O_{\beta,K,h}(\sqrt N[1+\log(2N)]^{3/2})\). For any sequence \(h=o(\log N)\), it is \(N^{1/2+o(1)}\), hence \(o(N)\). For large thickness the exponential comparison cost can make (6) uninformative; the statement does not claim a uniform polynomial thickness bound.

## Boundary comparison at finite width

Work on an established finite transverse strip with infinite longitudinal coordinate. Its ordinary positive transfer matrix gives the conditional independence and boundary dependence used here. All sources remain finite, and its original straight baseline is longitudinally translation invariant.

Write the exterior scores

\[
H_+=\sum_{i=h+1}^{N}E_i,\qquad
H_-=\sum_{i=-N}^{-h-1}E_i.
\tag{7}
\]

Given the entire physical slab, the upper and lower exteriors are conditionally independent. Their conditional laws depend only on the boundary slices at \(h\) and \(-h\), respectively. The central part of \(B_N\) is slab-measurable. Therefore the actual finite-width conditional susceptibility is

\[
U_{N,h,u}^{\rm strip}
=v_+(\sigma_{\{z=h\}})+v_-(\sigma_{\{z=-h\}}),
\tag{8}
\]

where \(v_+\) and \(v_-\) are the conditional variances of \(H_+\) and \(H_-\) in their respective exterior laws.

For the upper boundary use the physical reference law \(\nu_+\) with amplitude \(u\) only on

\[
[\,2h-N,N\,]=[\,h-n,h+n\,].
\tag{9}
\]

This source is reflection symmetric about \(z=h\). The actual law adds amplitude \(u\) on the \(2h\) remote rungs \([-N,2h-N-1]\). Thus, with \(R_+=\sum_{i=-N}^{2h-N-1}E_i\),

\[
\frac{d\mu_{N,u}}{d\nu_+}
=\frac{e^{uR_+}}{\nu_+(e^{uR_+})}
\le e^{8\beta uh}\le e^{8\beta h}.
\tag{10}
\]

Indeed \(|R_+|\le4\beta h\), so the numerator-to-normalizer ratio is at most \(e^{8\beta uh}\). This is an actual finite-source density comparison on the same strip.

Both laws have the same couplings in the upper half-space and on its boundary. Consequently \(v_+\) is exactly the same conditional-variance function in the two laws. Under the reflected reference, the plane susceptibility for its \((2n+1)\)-rung source is

\[
U_{n,u}^{+,{\rm plane}}=2v_+.
\tag{11}
\]

Apply the plane fluctuation theorem at this fixed width, after translating its center to \(h\). Since the mean minimizes \(L^2\) distance to constants, (10) implies

\[
\begin{aligned}
\operatorname{sd}_{\mu_{N,u}}(v_+)
&\le\|v_+-\nu_+v_+\|_{L^2(\mu_{N,u})}\\
&\le e^{4\beta h}\|v_+-\nu_+v_+\|_{L^2(\nu_+)}
\le\tfrac12 e^{4\beta h}T_n.
\end{aligned}
\tag{12}
\]

The lower boundary has the analogous reflected reference with source on \([-N,N-2h]\), centered at \(-h\). It gives the same bound for \(v_-\). The \(L^2\) triangle inequality in the actual law, without assuming independence of its two boundary slices, proves

\[
\boxed{\quad
\operatorname{sd}_{\mu_{N,u}}(U_{N,h,u}^{\rm strip})
\le e^{4\beta h}T_n.
\quad}
\tag{13}
\]

No pointwise comparison of conditional variances under different laws is used: the exterior conditional-variance function itself is unchanged, and only its observed boundary distribution is transported.

## Finite-observation passage

Let

\[
\ell_{\rm slab}
=\mu_{N,u}(B_N-\mu_{N,u}B_N\mid\mathscr S_h)
\tag{14}
\]

at the current finite width. The exact conditional-variance identity gives

\[
\mu_{N,u}U_{N,h,u}^{\rm strip}
=\mathcal V_{N,u}-I_{N,h}^{\rm strip}(u).
\]

The accepted finite-width Fisher estimate \(I_{N,h}^{\rm strip}(u)\le F_{N,h}\), together with (13), therefore gives

\[
\|U_{N,h,u}^{\rm strip}-\mathcal V_{N,u}\|_2
\le e^{4\beta h}T_n+F_{N,h}.
\tag{15}
\]

The source moment input from [signed-spatial-third-response.md](../work/signed-spatial-third-response.md#uniform-score-moment), applied to the full \(2N+1\) rungs, and conditional Jensen yield

\[
\|\ell_{\rm slab}\|_2^2\le F_{N,h},\qquad
\|\ell_{\rm slab}\|_{p_N}^2\le\mathcal W_N.
\]

The same interpolation as in the plane theorem gives

\[
\|\ell_{\rm slab}\|_4^2\le J_{N,h}.
\tag{16}
\]

For a finite observed set \(D\subset\{|z|\le h\}\), the tower rule for conditional variance is

\[
\operatorname{Var}(B_N\mid\sigma_D)
=\mu_{N,u}(U_{N,h,u}^{\rm strip}\mid\sigma_D)
+\operatorname{Var}(\ell_{\rm slab}\mid\sigma_D).
\tag{17}
\]

Conditional expectation contracts \(L^2\), and the second term has \(L^2\) norm at most \(\|\ell_{\rm slab}\|_4^2\). Combining (15)–(17) proves

\[
\|\operatorname{Var}(B_N\mid\sigma_D)-\mathcal V_{N,u}\|_2
\le T_{N,h}^{\rm slab}.
\tag{18}
\]

At fixed \(N,h,D\), local canonical convergence passes all joint probabilities involving \(D\) and \(B_N\) through the transverse-width limit. Finite energy makes every \(D\)-pattern positive, so its conditional first and second moments converge. Thus the canonical law inherits (18). Exhaust the complete physical slab by finite observed sets. Because \(B_N\) is bounded at fixed \(N\), the conditional first and second moments converge in every finite \(L^p\), and their variances converge in \(L^2\). Equation (18) then proves (5). This passage uses neither conditional independence nor a boundary-only representation in the canonical infinite-width state.

For completeness, \(\mathcal W_N=O_{\beta,K}(Np_N^2)\), \(\vartheta_N=1/2-1/(p_N-2)\), and \(F_{N,h}\ge C_E>0\). Hence

\[
J_{N,h}
=\sqrt{F_{N,h}\mathcal W_N}
\left(\frac{\mathcal W_N}{F_{N,h}}\right)^{1/(p_N-2)}
=O_{\beta,K}\!\left(\sqrt{N[h+\log(2N)]}[1+\log(2N)]\right).
\tag{19}
\]

The last factor is bounded above uniformly in \(N,h\), because the logarithm of its numerator is at most a model constant plus \(\log N+2\log p_N\), and \(p_N-2\ge2\log(2N)+2\). Equations (4) and (19) prove (6).

## Actual mixed-law transport

Let \(Q_{s,t}=Q_{N,h;s,t}\) be the actual mixed-source slab law with amplitudes \(s\) on the lower exterior, \(t\) on the upper exterior, and \((s+t)/2\) on the central slab. Put \(d=|t-s|\) and

\[
C_{\rm out}=16\beta\max\{s,t\}\,h+L_nd^2,\qquad
L_n=\beta^2\left[1+\frac{4\pi^2}{3}K^2+8K^2\log(2n)\right].
\tag{20}
\]

The accepted [outgoing physical mixed-slab theorem](../work/mixed-slab-entropy.md#physical-source-and-theorem) gives \(D_2(Q_{s,t}\Vert P_{N,h,s})\le C_{\rm out}\), and likewise with \(s\) replaced by \(t\). Therefore

\[
\boxed{\quad
|Q_{s,t}(U_{N,h,s})-P_{N,h,s}(U_{N,h,s})|
\le T_{N,h}^{\rm slab}\sqrt{e^{C_{\rm out}}-1}.
\quad}
\tag{21}
\]

This follows by pairing the centered susceptibility under its own \(P_{N,h,s}\) with the centered comparison density in \(L^2(P_{N,h,s})\). There is no change of its conditioning law.

For normalized bulk susceptibility use the accepted lower bound

\[
\mathcal V_{N,s}\ge v_N^{\min}
=2\beta^2\operatorname{sech}^2(6\beta)(2N+1).
\tag{22}
\]

The deterministic-variance comparison in (5), paired directly with \(dQ_{s,t}/dP_{N,h,s}\), gives

\[
\boxed{\quad
\left|\frac{Q_{s,t}(U_{N,h,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{T_{N,h}^{\rm slab}}{v_N^{\min}}e^{C_{\rm out}/2}.
\quad}
\tag{23}
\]

The analogous conclusion holds for \(U_{N,h,t}\) and its own endpoint variance. In particular, for \(h=o(\log N)\) and fixed admissible \(s,t\), the right side of (23) is

\[
N^{-1/2+4\beta^2K^2d^2+o(1)}.
\tag{24}
\]

It tends to zero if \(8\beta^2K^2d^2<1\). With a fixed strict margin \(8\beta^2K^2d^2\le1-\varepsilon\), the conclusion is uniform over endpoint amplitudes and has bound \(N^{-\varepsilon/2+o(1)}\). Thus the leading extensive conditional susceptibility cancels even after transport to the actual mixed complete-slab law in this regime.

## Logarithmic slab thickness

Fix \(\gamma\ge0\). For integers \(N\ge1\) and \(0\le h<N\) satisfying \(h\le\gamma\log N\), equation (6) gives

\[
T_{N,h}^{\rm slab}
\le C_{\beta,K,\gamma}\,e^{4\beta h}\sqrt N
[1+\log(2N)]^{3/2}.
\tag{25}
\]

Indeed \(N-h\le N\), \(h+\log(2N)=O_\gamma(1+\log(2N))\), and \(e^{4\beta h}\ge1\), so each of the three terms in (6) has this bound. Write \(m=\max\{s,t\}\). Since \(L_{N-h}\le L_N\), (23) and (25) imply, for either endpoint \(u\in\{s,t\}\),

\[
\boxed{\quad
\left|\frac{Q_{s,t}(U_{N,h,u})}{\mathcal V_{N,u}}-1\right|
\le C_{\beta,K,\gamma}\,
N^{-1/2+4\beta^2K^2d^2+(4\beta+8\beta m)\gamma}
[1+\log(2N)]^{3/2}.
\quad}
\tag{26}
\]

Here the density factor contributes \(e^{8\beta m h}(2N)^{4\beta^2K^2d^2}\); the remaining model factor is uniformly bounded for \(s,t\in[0,1]\). Thus positive logarithmic half-thickness is allowed whenever
\(8\beta^2K^2d^2+(8\beta+16\beta m)\gamma<1\).
A simpler sufficient uniform margin is

\[
8\beta^2K^2d^2+24\beta\gamma\le1-\varepsilon,
\qquad \varepsilon>0,
\quad\Longrightarrow\quad
\left|\frac{Q_{s,t}(U_{N,h,u})}{\mathcal V_{N,u}}-1\right|
\le C_{\beta,K,\gamma}\,
N^{-\varepsilon/2}[1+\log(2N)]^{3/2}.
\tag{27}
\]

This is the same actual mixed-law cancellation as (23); the allowed logarithmic thickness does not change its transport direction or yield uniform-endpoint entropy.

## Scope and review

The new comparison is (10)–(13): the same exterior conditional-variance function is controlled in a shorter reflected source, then transported by a physical finite-source density. The Fisher theorem, signed row moment bound, canonical local stability, lower variance estimate, outgoing mixed-source Rényi estimate, and the new plane fluctuation theorem are used at their stated interfaces.

The resulting absolute transported errors can be much larger than \(h+\log N\). Moreover, the endpoint entropy identity involves \(P_{N,h,t}(U_{N,h,s})\), whereas (21) and (23) concern \(Q_{s,t}(U_{N,h,s})\). They do not replace that endpoint transport or prove logarithmic endpoint entropy. The statement also defines no conditional variance of an infinite homogeneous row source.

The independent [actual-file review](slab-susceptibility-fluctuation-review.md) passed all twenty-four equations after completing its separate audit of the plane input. It checked the exact density exponent, identical exterior conditional-variance function, centered-to-unconditional variance comparison, projected fourth moment, finite-observation passage, and actual mixed-law normalization. The coordinating lattice-response author also read and independently reconstructed the complete source without a correction. No navigation file, old verification, numerical scan, or commit is part of this derivation.

The result has been promoted to the [canonical slab theorem](../work/slab-susceptibility-fluctuation.md). The source author read that complete actual canonical file and compared it with this reviewed source: all twenty-four equations, constants, proofs, and scope statements are unchanged; only dependency links and the review paragraph were adapted. This author promotion-equivalence check passed without a correction. The separate independent source review above preceded promotion, and the final [independent actual-canonical review](slab-susceptibility-fluctuation-review.md#canonical-actual-file-review) also passed all twenty-four equations without a correction.

The subsequent logarithmic-thickness corollary (25)–(27), explicit integer domains in (1), and two scoped historical pointers passed a separate [independent addendum review](slab-susceptibility-fluctuation-review.md#logarithmic-thickness-addendum-review). The coordinating lattice-response author read that audit and checked the displayed exponents and transport scope.
