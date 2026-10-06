# Read-only checkpoint: singleton transport and the native surplus profile

Written 2026-10-06 by the 3.3.2 amplitude branch. This is a separate audit and corollary of an equal-status unit, not a modification of that unit. The fixed pure-power amplitude, full-sequence scalar drift, and original three-dimensional conformal-limit target remain open.

## 1. Immutable inputs and reading depth

The following complete files were fetched at repository commit `f698ba07ee7d7bc709bd7314096ba1ded6e4a71f`, under `research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/`. All three were read in full. Local copies were checked against their Git blob IDs.

| File | Bytes | Git blob | SHA256 |
| --- | ---: | --- | --- |
| `exact-singleton-product-transport.md` | 23870 | `d1e49d2446f7d18e567958f4dfdfcd2ccf9e0337` | `68d7a5360dfd3ad085ca25357e84b8ae8053f08420800307e96eb1b4ecdc1482` |
| `review-exact-singleton-product-transport.md` | 23507 | `9044a2f048005a49d224219b5d9137682ca9caee` | `0451ea9dc7fcc0adc2a2c699a9a9db8f765234b715d5d8623128217339a1d887` |
| `positive-field-singleton-response.md` | 26050 | `2c61d53de3ea2c0a06a18781978b7428a251ef20` | `b07b6957d484dbb5411e8167183afa05b7eb0a5965aabdeed6bcdc293deef5ac` |

The adopted result is Theorems 1–2 of the new transport proof. The older response note records the preceding gap, the ghost slack, replica-cone limitations, and other routes; its old unresolved status is superseded for this particular inequality. The new theorem does not depend on its computational separator or its other literature branches. The new proof and the complete mathematical review were audited; their finite checker was not fetched or rerun in this checkpoint. Reported checker execution is not used as a proof premise here.

The primary source [Duminil-Copin–Lis–Qian, arXiv:2107.12880v2, Section 3.2, Lemmas 3.2–3.3](https://arxiv.org/html/2107.12880v2#S3.SS2), including both component proofs, was reopened and read. The source-addition statement requires the added source set to lie inside the connection target. Its other source set is arbitrary. The current application respects that condition, including overlap of the two currents' source sets. No planar crossing, RSW, or conformal conclusion from that paper is imported. The needed arbitrary-coupling finite-graph case is also proved directly in the new unit note.

The underlying switching identity and GKS inequalities are retained finite-Ising inputs; this checkpoint is not a new full reading of their original papers. The current partition factors, symmetric differences, domain-monotonicity use, and resulting finite inequalities were checked directly below. The older response note's Ellis–Monroe/Newman and later-preprint branches are not adopted here, and their primary proofs were not newly audited.

## 2. Independent check of the finite theorem

Use a finite zero-field ferromagnetic graph with finite couplings. For an odd **occurrence list** \(P=(p_1,\ldots,p_k)\), set

\[
g(L)=\langle\sigma_L\rangle,\qquad
S_x(P)=\sum_{i=1}^kG_{xp_i}\,g(P\setminus i),\qquad
D_x(P)=S_x(P)-g(xP).
\tag{ST1}
\]

The claimed conclusion, including repeated physical marks and occurrences at a root, is

\[
\boxed{D_u(P)\ge G_{uw}D_w(P)\ge0.}
\tag{ST2}
\]

The delicate component comparison is valid. For this normalized-current step, first work in the connected positive-coupling case with nonzero source partitions; the spin-polynomial extension to all nonnegative couplings is made below. For the component \(C_p=S\) avoiding the added pair \(B=\{u,w\}\), the laws with sources \((T,B)\) and \((T,0)\) retain the same inside weight and the same outside first-current partition \(Z_{T\setminus S}(G\setminus S)\). Their ratio, when the common weight is nonzero, is exactly

\[
\frac{Q^{T,B}(C_p=S)}{Q^{T,0}(C_p=S)}
=\frac{G_{uw}^{G\setminus S}}{G_{uw}^{G}}\le1.
\tag{ST3}
\]

The inequality deletes edges and uses GKS monotonicity of the two-point function. Zero common weights are handled before division. Thus the probability of hitting the target pair increases even if \(T\cap B\ne\varnothing\); no order for a pair of remote added sources is asserted.

For distinct ports avoiding distinct roots, the root-port count \(K_x\) is odd and at least one under \(Q_x=Q^{0,\{x\}\cup P}\), and switching gives \(D_x=g(xP)E(K_x-1)\). The augmented law has sources \((\{w\}\cup P,\{u,w\})\), which share \(w\). Its total source set is \(\{u\}\cup P\). On it the two roots are connected. The switching prefactors are respectively \(g(uP)\) and \(G_{uw}g(wP)\), with both unnormalized sides divided by \(Z_0^2\). The positive remainder in equation (14) of the input consequently has the stated sign. In particular, it does not erase the first-current source partition or silently keep that current fixed during the change of source law.

One finite pendant vertex per port occurrence, coupled with \(L>0\), gives \(D_x^{\rm clone}=(\tanh L)^kD_x\) while leaving the original spin law and root pair function unchanged. Dividing by this positive factor proves all repeated-mark cases. Finite-coupling continuity then includes disconnected graphs and zero couplings without defining a current probability with zero denominator. The case \(u=w\) is equality.

A finite ghost implements arbitrary finite \(h\ge0\). For odd \(P\), the centered product slack is exactly \(D_u-G_{uw}D_w\). For even \(P\), adjoining one ghost occurrence makes the list odd; the ghost's own coefficient cancels using \(G_{ww}=1\). The empty list gives zero on both sides. Hence

\[
0\le \operatorname{Cov}_h(\sigma_u,\sigma_P)
\le\sum_{i=1}^k
\operatorname{Cov}_h(\sigma_u,\sigma_{p_i})
\langle\sigma_{P\setminus i}\rangle_h
\tag{ST4}
\]

has the asserted scope. This audit found no further correction to the written proof. The finite-spin inequality passes to fixed marked products in the infinite-volume free state without invoking an extra augmented-current limit theorem.

The 3.3.2 root independently read the complete pinned main proof and checked the component factorization with shared sources, target-pair comparison, switching normalizers, finite clones, and ghost parity. The root also checked the full-Taylor corollary below. This records a second main-proof reading; the root did not newly read the complete review and older dependency, which were read by this amplitude branch.

## 3. A native consequence: transport of the nonlinear magnetization deficit

Let \(f\ge0\) be a nonzero finite source, \(Y=\sum_xf_x\sigma_x\), and \(z>0\). Define

\[
M(z)=\langle e^{zY}\rangle,\quad
\ell_x=(Gf)_x,\quad
m_x(z)=\frac{\langle\sigma_xe^{zY}\rangle}{M(z)},\quad
W_x(z)=z\ell_x-m_x(z).
\tag{ST5}
\]

Sum (ST2) over every odd occurrence list with nonnegative weight \(z^k\prod_i f_{p_i}/k!\). Repetition is essential: these are exactly the Taylor coefficients of the exponential, not sums over distinct source sets. Selecting one port in the pairing term and using zero-field spin-flip symmetry gives

\[
\begin{aligned}
\sum_{k\ {\rm odd}}\frac{z^k}{k!}
 \sum_{p_1,\ldots,p_k}\Bigl(\prod_i f_{p_i}\Bigr)S_x(P)
 &=z\ell_x M(z),\\
\sum_{k\ {\rm odd}}\frac{z^k}{k!}
 \sum_{p_1,\ldots,p_k}\Bigl(\prod_i f_{p_i}\Bigr)g(xP)
 &=\langle\sigma_xe^{zY}\rangle.
\end{aligned}
\tag{ST6}
\]

Every series is absolutely convergent since \(|Y|\le\|f\|_1\). More explicitly, the sum of absolute order-\(k\) terms is bounded by \((k+1)\|f\|_1^kz^k/k!\). The summed deficit is \(M(z)W_x(z)\). The positive, root-independent normalizer cancels, proving

\[
\boxed{W_u(z)\ge G_{uw}W_w(z)\ge0.}
\tag{ST7}
\]

This is a same-state consequence of the exact transport theorem for \(z>0\). The function \(W_x\) is odd in \(z\), so the displayed inequality reverses for negative \(z\). It is not a comparison between different Gibbs fields or differently normalized current ensembles.

For the actual critical Gaussian source \(f_N=b_Ne^{-|x|^2/(2N^2)}\), fix \(N,z\), first take the free-box limit for a finite source cutoff, then remove the cutoff in \(\ell^1\). The deterministic source-tail bound controls \(e^{zY}\), its one-spin insertions, and the denominator. Also \(|G_{xy}|\le1\) controls \(Gf\). This passes (ST7) with no assertion of a finite-box estimate relative to the eventual infinite-volume Binder constant. No general infinite non-summable field is used.

Use the unit-variance source, so \(\mu_N(x)=f_N(x)\ell_{N,x}\) is a probability measure. The even-Taylor note gives

\[
\mathscr D_N(z)\nu^\star_{N,z}(x)
=z^2\mu_N(x)(1-\rho_{N,x}(z))
=z f_N(x)W_{N,x}(z),\qquad
\rho_{N,x}(z)=\frac{m_{N,x}(z)}{z\ell_{N,x}}.
\tag{ST8}
\]

For \(z>0\), \(\mathscr D_N(z)>0\) and \(f_N(x)>0\). Therefore (ST7) yields the exact surplus-profile transport

\[
\boxed{\frac{\nu^\star_{N,z}(u)}{f_N(u)}
\ge G_{uw}\frac{\nu^\star_{N,z}(w)}{f_N(w)}.}
\tag{ST9}
\]

Root interchange gives the reverse comparison with the same factor. The scalar surplus normalizer cancels exactly. Spin-flip symmetry extends the profile conclusion to negative real \(z\) by replacing \(z\) by \(|z|\).

At fixed \(N\), the Taylor expansion is

\[
W_{N,x}(z)=\frac{z^3}{6}\ell_{N,x}a_N(x)+O_N(z^5),\qquad
a_N(x)=\frac{-\kappa_4(\sigma_x,Y_N,Y_N,Y_N)}{\ell_{N,x}}.
\tag{ST10}
\]

Taking \(z\downarrow0\) in (ST7) gives \(\ell_{N,u}a_N(u)\ge G_{uw}\ell_{N,w}a_N(w)\). This agrees with the selected four-mark marginal \(\nu^\star_{N,0}(x)=\mu_N(x)a_N(x)/B_N\); no scale limit is involved.

## 4. What this controls, and the remaining signed integral

Writing \(A_x=1-\rho_x\), (ST7) is

\[
G_{uw}\frac{\ell_w}{\ell_u}A_w
\le A_u\le
G_{uw}^{-1}\frac{\ell_w}{\ell_u}A_w
\tag{ST11}
\]

when \(G_{uw}>0\). In the actual fixed lattice, a fixed distinct neighboring pair has \(G_{uw}<1\). Even if a separate estimate makes \(\ell_w/\ell_u\to1\), the displayed interval retains a fixed multiplicative width. Thus this result supplies positive profile transport but does not itself supply a root modulus tending to one at the required rate.

The exact native scalar flow remains

\[
\partial_{\log N}\log M_N(z)
=-\mathscr D_N(z)\bigl[\mathfrak q_N(z)-k_N\bigr],\qquad
\mathfrak q_N(z)=\sum_x\frac{|x|^2}{N^2}\nu^\star_{N,z}(x),\quad
k_N=\sum_x\frac{|x|^2}{N^2}\mu_N(x).
\tag{ST12}
\]

The coefficients \((|x|^2/N^2-k_N)f_N(x)\) change sign. Neither (ST4) nor (ST7) can be multiplied by those coefficients and summed while retaining its one-sided order. The new theorem does not establish radial stochastic ordering between \(\nu^\star\) and \(\mu\), nor identify their centered radial expectation. In particular it has not shown convergence of

\[
\int_{t_0}^{T}\mathscr D_{e^t}(z)
\bigl[\mathfrak q_{e^t}(z)-k_{e^t}\bigr]\,dt
\quad\text{as }T\to\infty.
\tag{ST13}
\]

The surplus note already keeps its exact normalizer and proves \(\mathscr D_N(z)\asymp_z B_N\) for fixed nonzero real \(z\). Equations (ST7)–(ST9) improve transport of its selected spatial profile; they do not improve that scalar mass to a positive limiting value or to an integrable centered drift. A future use would need a further quantitative spatial estimate or a signed cancellation compatible with the radial score. No higher signed-slot cumulant PSD statement is inferred from a nonnegative-field singleton-product inequality.

The fixed pure-power variance primitive is a separate unresolved requirement. The adopted external-unit result and the new same-state profile corollary have been retained without promoting them to a proof of full-sequence convergence or of the original non-Gaussian conformal limit.

## 5. Local batch dependencies

The current-flow statements and exact surplus normalization above refer to the completely audited `batch11-source-even-taylor-surplus.md`, SHA256 `cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9`, especially (ES13)–(ES19), (ES24), and (ES29). Its full independent review is `batch11-amplitude-review-even-taylor-surplus.md`, SHA256 `b07a527a7cfb1e0e2ccd8678076faa21deecc318be92ffe73ca8d77e694da510`. Their fixed-source, source-order, weighted-location, and infinite-volume passage scopes are retained. No unpublished claim from a different unit is imported without the proof audit recorded in Sections 1–2.
