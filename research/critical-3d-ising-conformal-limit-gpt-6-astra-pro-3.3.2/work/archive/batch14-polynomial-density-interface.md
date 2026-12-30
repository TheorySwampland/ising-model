## 10. A growing-window chi-square budget with the actual mixing modulus

Historical derivation note: the later independent review identified that each mixing-budget constant written below as \(C_Z\) must read \(C_{Z,\kappa}\). The final consolidated theorem makes this dependence explicit in (B3), (B5), and (B12); the Taylor moment and density constants do not acquire this dependence. The derivation below is retained to record its initial form.

The new density bound does not supply a rate for local current-IIC mixing. It does give a precise way to use such a rate without first bounding the source order. Fix integers

\[
R+1\le L<d\le N,\qquad 0<\kappa<1/3.
\tag{B1}
\]

Let \(\mathfrak c_R(L)\) and \(\eta_R(d)\) be the actual single-pair inner/outer mixing and local-IIC TV moduli in the pinned odd source-channel theorem, equations (23)–(25). The current in those definitions is a single source current; no mixing theorem for an arbitrary source set or defect domain is being added.

Set

\[
\mathcal S_\kappa(R,L,d)
=L^2(d-L)^{-\kappa}
+R^2(d-R)^{-\kappa}
+\mathfrak c_R(L)+\eta_R(d).
\tag{B2}
\]

For the complete far-list subprobability and its IIC repair, the following bound is unconditional:

\[
\boxed{
\operatorname{TV}(\widetilde q,\pi_{u,R})
\le\min\{1,C_Z\mathcal S_\kappa(R,L,d)\}.
}
\tag{B3}
\]

To prove it, condition on the exact ordered list on \(\mathsf F_d\). Its parity source set is nonempty and odd, lies outside \(u+\Lambda_d\), and has cardinality \(k\le m\). Apply the fully proved fixed-source bound to the translated window. Its coefficients are \(L^2\binom{k}{2}\), \(kR^2\binom{k-1}{2}\), and \(k\), followed by the two qualitative single-pair moduli. The rooted pairing bound gives

\[
\mathcal Q_{N,u}^z(m=2j+1)\le\frac{(z^2/2)^j}{j!},
\qquad
E_{\mathcal Q_{N,u}^z}(m^r)\le C_{r,Z}
\tag{B4}
\]

for every fixed integer \(r\). Therefore all the displayed coefficients can be averaged over the original far subprobability. Its missing mass is placed exactly on \(\pi_{u,R}\), giving no additional near-list term in (B3). In particular there is no division by \(p_{\mathrm{far}}\) in this step.

Let \(F=dq^{\mathrm{far}}/d\pi\), \(p=p_{\mathrm{far}}\), and let \(K\ge1\) denote the upper bound (D4). Then \(0\le F\le K\), \(E_\pi F=p\), and \(d\widetilde q/d\pi-1=F-p\). Its positive and negative centered parts have the same mean, equal to \(\operatorname{TV}(\widetilde q,\pi)\). Since \(F-p\in[-p,K-p]\), the elementary mean-zero calculation yields

\[
\boxed{
\begin{aligned}
\chi^2(\widetilde q\Vert\pi)
&=E_\pi(F-p)^2\\
&\le
\min\{p(K-p),\,K\operatorname{TV}(\widetilde q,\pi)\}\\
&\le
K\min\{1,C_Z\mathcal S_\kappa(R,L,d)\}.
\end{aligned}
}
\tag{B5}
\]

For the genuinely conditioned probability, the normalizer is explicit:

\[
\operatorname{TV}(\widetilde q,\pi)
=p\,\operatorname{TV}(q^{\mathrm{cond}},\pi),
\qquad
\chi^2(\widetilde q\Vert\pi)
=p^2\,\chi^2(q^{\mathrm{cond}}\Vert\pi).
\tag{B6}
\]

This follows by substituting \(d q^{\mathrm{cond}}/d\pi=F/p\). Thus (B5) controls the conditional chi-square as well, with the necessary factor \(p^{-2}\).

One explicit sufficient, still conditional, power-window regime is as follows. Fix \(0<\alpha<\kappa/140\), take

\[
R_N=\lfloor N^\alpha\rfloor,\quad
L_N^{\mathrm{buf}}=\lfloor N^{\kappa/8}\rfloor,\quad
d_N=\lfloor N^{1/2}\rfloor.
\tag{B7}
\]

These radii are admissible for large \(N\). The density factor is \(O(R_N^{35})\), and the two explicit terms in (B2), after multiplication by this factor, tend to zero: their exponents are at most \(35\alpha-\kappa/4<0\) and \(37\alpha-\kappa/2<0\). Moreover \(p_{\mathrm{far}}\to1\) by the retained susceptibility growth. Therefore the additional condition

\[
R_N^{35}
\left[
\mathfrak c_{R_N}(L_N^{\mathrm{buf}})+\eta_{R_N}(d_N)
\right]\longrightarrow0
\tag{B8}
\]

would imply \(\chi^2(q^{\mathrm{cond}}\Vert\pi_{u,R_N})\to0\) and \(\chi^2(\widetilde q\Vert\pi_{u,R_N})\to0\), uniformly in macroscopic roots and bounded positive tilts. Equation (B8) is not proved. Fixed-radius convergence of the two moduli cannot establish it at \(R_N=N^\alpha\).

For the actual unconditioned law, (D20) adds the explicit near-list error to the TV comparison. Its singular part precludes an unconditioned chi-square statement relative to the IIC at finite \(N\).

## 11. The centered spatial score remains a separate estimate

For a nearest-neighbor \(w\) of \(u\), choose \(R\ge1\) so the edge \(e=\{u,w\}\) lies in \(E(W)\). Define

\[
\Psi_e(n)=t^{1-2(n_e\bmod2)},\qquad
\xi_e=\Psi_e-1,
\]

\[
\mathcal H_W(T)=
\frac{Z_{\{w\}\triangle T}^{W}}{Z_{\{u\}\triangle T}^{W}}-1.
\tag{B9}
\]

The pinned boundary-parity proof gives, under the rooted IIC,

\[
E_\pi\mathcal H_W=0,\qquad
E_\pi\mathcal H_W^2\le(t^{-1}-t)d_{u,w}(W),
\tag{B10}
\]

where \(d_{u,w}(W)\) is the TV distance between the two IIC exterior restrictions. The exterior includes crossing edges. The conditional inner current kernel in (D12) makes

\[
E[\xi_e\mid T,\mathsf F_d]=\mathcal H_W(T).
\]

On the entire actual Taylor law, the exact source-toggle identity gives

\[
E_{\mathcal Q_{N,u}^z}\xi_e
=\frac{H_{N,w}(z)}{H_{N,u}(z)}-1.
\]

Consequently the full response splits as

\[
\boxed{
\frac{H_{N,w}(z)}{H_{N,u}(z)}-1
=
\langle\mathcal H_W,F-p\rangle_{L^2(\pi)}
+\varepsilon_{\mathrm{near}},
\qquad
|\varepsilon_{\mathrm{near}}|
\le (t^{-1}-1)\delta_{N,u,z;d}.
}
\tag{B11}
\]

The last constant bounds \(|\xi_e|\), because \(t^{-1}-1\ge1-t\). The equality uses the actual near-list contribution, rather than a nonexistent projection identity on a list with extra interior sources.

Combining (B5), (B10), and (B11) gives the concrete bound

\[
\boxed{
\left|\frac{H_{N,w}(z)}{H_{N,u}(z)}-1\right|
\le
(t^{-1}-1)\delta_{N,u,z;d}
+\left[
(t^{-1}-t)d_{u,w}(W)
K\min\{1,C_Z\mathcal S_\kappa(R,L,d)\}
\right]^{1/2}.
}
\tag{B12}
\]

Without \(L<d\), replace the final minimum by one. This is the complete-source version of the finite-port centered boundary budget, with a source-uniform polynomial density at the explicit mesoscopic scale. It is an interface for the missing signed spatial input. No rate has been supplied for \(d_{u,w}(W)\) or for the growing-window moduli.

In particular, multiplication by \(N\) in (B11) still requires control of the signed inner product itself, or a sufficient decay of the product in (B12) after multiplication by \(N^2\). With \(d=R\le bN^{1/36}\), the near term already satisfies \(N\delta\to0\) by \(\chi_N/N^{4/3}\to\infty\); the boundary pairing remains unestimated at that first-order scale.

The old positive-tilt profile theorem already gives its own order-\(1/N\) bound on neighboring Gaussian magnetization profiles and an order-\(z^2/N\) bound on the normalized nonlinear profile. These are prior results, not consequences newly claimed from (B12). They still allow a nonzero macroscopic response and do not determine the centered radial primitive.

## 12. Scope and source

The substantive new argument sums the complete positive Taylor series before estimating its variable source cardinality. It obtains upper and lower local density bounds at an explicit growing radius, with exact defect and source normalizers and an explicit singular near-list remainder. The result concerns internal count marginals after summing every source order. It does not assert convergence or absolute continuity of the full distant label geometry, whole infinite current configurations, or entire IIC component records.

The pinned peer input is [finite-cube-reflection-polynomial-density.md at 9996b6f](https://github.com/TheorySwampland/ising-model/blob/9996b6f663059cc14f1e9d1d6adf0dee2839449c/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.3/work/finite-cube-reflection-polynomial-density.md), Git blob 08c2cbf173a99bbccb694732d1fc05f3263b3185. Its full proof, its complete independent review, and the predecessor radius-density and source-normalized Simon–Lieb proofs were read and reconstructed. The boundary-parity source-martingale and local odd source-channel proofs were also read completely. Their old fixed-port bound \(C_kR^{20k+17}\) retains its fixed-\(k\) quantifier; it is not averaged without a bound on \(C_k\).

The own-unit input [full-taylor-local-current-limit.md](../full-taylor-local-current-limit.md) was read in full. Its complete source law, repeated-label convention, occurrence estimate, and fixed-window local IIC limit are retained. The native Gaussian bounds were checked in [positive-tilt-source-multiplicity.md](../positive-tilt-source-multiplicity.md), the Gaussian part of §7 including (PT27)–(PT29a), and [positive-tilt-radial-response.md](../positive-tilt-radial-response.md), §§1–3. The complete [susceptibility-growth adoption proof](../review-susceptibility-growth-adoption.md) was reread for the strict \(N^{4/3}\) consequence.

The applicable primary portions were reopened: [Duminil-Copin–Panis v2](https://arxiv.org/html/2404.05700v2), (1.6)–(1.7) and the sharp-length convention; [ADCTW, 2018 author PDF](https://www.unige.ch/~duminil/publi/2018universality_pfaffian.pdf), Appendix A on PDF indices 47–49; and [Panis v1](https://arxiv.org/html/2406.15243v1), Theorem 2.4, Theorem 3.1 with its local construction, and Section 5. The applicable current-IIC input is qualitative in dimension three. Existing corrections to the displayed good-event complement, FK domination, endpoint box and order of regular-scale choice are retained from the previous own-unit audit. No higher-dimensional quantitative conclusion is imported.

The separate source audit records exact hashes and distinguishes full-document reading from the targeted Gaussian and older-primary checks. These proofs and inequalities are analytical; no finite-current cutoff, mathematical executable or prior checker was run.
