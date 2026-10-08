# Actual endpoint density and susceptibility transport

Research date: 2026-10-08. This note gives an explicit order-two density bound between the actual uniform finite-segment endpoints, including saturated source amplitudes. Combining it with the established complete-plane or complete-slab susceptibility fluctuation controls the opposite endpoint expectation \(P_t(U_s)\). The resulting cancellation window has \(N|t-s|^2\) bounded by a sufficiently small multiple of \(\log N\). It is smaller than the previously proved entropy-continuity window; no improvement of that window or fixed-strength logarithmic endpoint entropy is asserted.

The density estimate uses the existing weighted finite-volume outward comparison. No canonical physical model at amplitude \(2t-s\), no infinite enhanced-line state, and no replacement of a transported susceptibility by a matching-law expectation is used.

## Source and constant

Let \(\beta=\beta_c\), \(K=K_{\rm IR}\), \(N\in\mathbb Z_{\ge1}\), and use the actual reflected segment family

\[
X_i=\sigma_{(0,0,i)}\sigma_{(1,0,i)},\qquad
B_N=2\beta\sum_{i=-N}^N X_i,
\qquad
\mu_{N,\theta}=\frac{e^{\theta B_N}}{\mu_0e^{\theta B_N}}\mu_0,
\quad 0\le\theta\le1.
\tag{1}
\]

The baseline \(\mu_0\) is the prescribed straight twist. Its selected coupling is \(-\beta\), so every actual endpoint has selected coupling \(-\beta+2\beta\theta\) and remains critically dominated. Every source in (1) is finite and bounded. Put

\[
m=2N+1,\qquad
b=\max\{1,2K\},\qquad
q^2=\frac{\pi^2}{3}-1,
\qquad
h_N=2\sum_{j=1}^{N+1}\frac1j-1.
\tag{2}
\]

For \(d=|t-s|\), define

\[
\eta_N(d)=8\beta b h_Nd,
\qquad
\mathfrak D_N(d)=
\frac{8\beta^2b^2q^2m d^2}{[1-\eta_N(d)]^2},
\quad \eta_N(d)<1.
\tag{3}
\]

**Endpoint density theorem.** Whenever (3) is defined, both directions satisfy

\[
\boxed{
D_2(\mu_{N,t}\Vert\mu_{N,s}),\quad
D_2(\mu_{N,s}\Vert\mu_{N,t})
\le\mathfrak D_N(d).
}
\tag{4}
\]

The same bound holds after restriction to any spin observation sigma-field, finite or infinite. If \(P_s,P_t\) are those restrictions, their actual likelihood ratio therefore obeys

\[
\left\|\frac{dP_t}{dP_s}\right\|_{L^2(P_s)}
\le e^{\mathfrak D_N(d)/2},
\qquad
\chi^2(P_t\Vert P_s)\le e^{\mathfrak D_N(d)}-1,
\tag{5}
\]

and likewise with \(s,t\) exchanged. This includes \(s=0\) or \(t=1\), or the reversed directions at those endpoints. Smallness of \(d\log N\) is required; an admissible doubled amplitude is not.

## Weighted finite-source proof

Use the accepted [weighted line comparison](../work/weighted-line-response.md), equations (2)–(9), for the physical coupling increment

\[
g_i=2\beta(t-s)\mathbf1_{\{-N,\ldots,N\}}(i).
\]

On the doubled row-endpoint space, let \(\mathcal H(g)\) and \(r(g)\) be the Hilbert–Schmidt and operator norms of
\(\sqrt{|g_i g_j|}G_c(x_i^\alpha,x_j^\gamma)\).
The established weighted bound and a direct finite-row Schur estimate give

\[
\mathcal H(g)^2\le16\beta^2b^2q^2m d^2,
\qquad
r(g)\le4\beta b h_Nd.
\tag{6}
\]

For the second estimate, each propagator is at most \(b/(1+|i-j|)\), and there are two endpoint labels. The maximum finite row sum is

\[
\max_{-N\le i\le N}\sum_{j=-N}^N\frac1{1+|i-j|}
=2\sum_{j=1}^{N+1}\frac1j-1=h_N.
\]

Indeed the sum at row \(i\) equals \(H_{N+i+1}+H_{N-i+1}-1\), maximized at zero by concavity of the harmonic sums. Multiplication by \(2b|g_i|\) proves the Schur bound. In particular \(h_N\le1+2\log(N+1)\).

Work first in a finite free box with the baseline couplings of \(\mu_{N,s}\). Write

\[
Y=(t-s)B_N,\qquad
\psi_\Lambda(\lambda)=\log\mu_{N,s}^{\Lambda}(e^{\lambda Y}).
\]

For a fixed \(\alpha>1\) with \(\alpha r(g)<1\), the weighted outward comparison gives

\[
0\le\psi_\Lambda''(\lambda)
\le\frac{\mathcal H(g)^2}{2[1-\alpha r(g)]^2},
\qquad 0\le\lambda\le\alpha.
\tag{7}
\]

Here \(\lambda>1\) may produce couplings outside the critically dominated interval. Those are only auxiliary finite-volume couplings, covered by the positive weighted comparison. The actual source endpoints at \(\lambda=0,1\) remain admissible.

For any twice differentiable convex \(\psi\) with \(\psi(0)=0\),

\[
\begin{aligned}
\psi(\alpha)-\alpha\psi(1)
={}&(\alpha-1)\int_0^1v\psi''(v)\,dv
+\int_1^\alpha(\alpha-v)\psi''(v)\,dv.
\end{aligned}
\]

The two nonnegative kernels have total integral \(\alpha(\alpha-1)/2\). Therefore (7) proves

\[
D_\alpha(\mu_{N,t}^{\Lambda}\Vert\mu_{N,s}^{\Lambda})
\le\frac{\alpha\mathcal H(g)^2}{4[1-\alpha r(g)]^2}.
\tag{8}
\]

The finite-source likelihood expression, rather than a canonical outward state, is what passes to full space: for fixed \(N,s,t,\alpha\), both \(e^{Y}\) and \(e^{\alpha Y}\) are bounded cylinder observables in the original admissible baseline. Their expectations converge under free-volume exhaustion. The normalized bounded local tilt at the actual endpoint identifies \(\mu_{N,t}\). Thus (8) passes to the actual complete-configuration laws. The same argument with baseline \(t\) and increment \(-g\) gives its reverse orientation, since the weighted norms are unchanged.

Take \(\alpha=2\) and use (6). The condition \(2r(g)<1\) is ensured by \(\eta_N(d)<1\), and the resulting constant is exactly (3)–(4). For any observed sigma-field, its density is the conditional expectation of the full likelihood ratio. Conditional Jensen bounds its second moment by the full one, proving (5) without a plane factorization assumption. The case \(d=0\) is interpreted directly, with identical endpoint laws and zero divergence.

## Variance refinement

The accepted weighted third-derivative estimate gives a sharper budget under the stronger smallness condition \(\eta_N(d)\le1/4\). Set

\[
c_3=(2\beta)^3C_{\rm sum}(2b),
\qquad
C_E=4\beta^2\left(1+\frac{2\pi^2}{3}K^2\right),
\qquad
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N.
\tag{8a}
\]

Here \(C_{\rm sum}(2b)\) is the explicit inherited raw-row third-cumulant constant used in [weighted-line-response.md, (16)](../work/weighted-line-response.md). The row potential of this increment is \(a(g)=2\beta d h_N\). Thus \(4ba(g)\lambda\le1/2\) for every \(0\le\lambda\le2\) when \(\eta_N(d)\le1/4\), and that accepted estimate gives \(|\psi_\Lambda'''(\lambda)|\le c_3m d^3\). The same bounded fixed-source passage as above applies.

The second derivative consequently differs from \(d^2\mathcal V_{N,s}\) by at most \(c_3m d^3\lambda\). Integrate this bound against the two positive kernels preceding (8). Their first moment divided by \(\alpha-1\) is \(\alpha(\alpha+1)/6\). For every \(1<\alpha\le2\),

\[
\boxed{
\left|D_\alpha(\mu_{N,t}\Vert\mu_{N,s})
-\frac\alpha2d^2\mathcal V_{N,s}\right|
\le\frac{\alpha(\alpha+1)}6c_3m d^3.
}
\tag{8b}
\]

The reverse formula uses its own baseline variance \(\mathcal V_{N,t}\). In particular the remainder coefficient is one at \(\alpha=2\). The two-sided expansion (8b) concerns the complete physical laws. Restriction gives only its upper bound for an observed law, not an expansion with observed Fisher information.

The established row variance bound \(\mathcal V_{N,u}\le C_E m\) gives the common observed upper budget

\[
D_\alpha(P_t\Vert P_s),\ D_\alpha(P_s\Vert P_t)
\le\widehat{\mathfrak D}_{N,\alpha}(d)
:=\frac\alpha2 C_E m d^2
+\frac{\alpha(\alpha+1)}6c_3m d^3,
\quad 1<\alpha\le2,\quad\eta_N(d)\le\tfrac14.
\tag{8c}
\]

Consequently every order-two transport conclusion below remains valid with \(\mathfrak D_N\) replaced by the smaller of that budget and \(\widehat{\mathfrak D}_{N,2}=C_E m d^2+c_3m d^3\), whenever the stronger smallness condition holds. No additional physical field extension is required.

## Actual complete-plane transport

Let \(\mathscr P\) observe every physical spin at \(z=0\), and set

\[
P_u=\mu_{N,u}|_{\mathscr P},\qquad
U_{N,u}=\operatorname{Var}_{\mu_{N,u}}(B_N\mid\mathscr P),
\qquad
\mathcal V_{N,u}=\operatorname{Var}_{\mu_{N,u}}B_N.
\tag{9}
\]

The accepted [plane susceptibility theorem](../work/plane-susceptibility-fluctuation.md), equations (3)–(8), supplies its explicit \(T_N\), uniform in \(u\), with

\[
\|U_{N,u}-P_uU_{N,u}\|_{L^2(P_u)}\le T_N,
\qquad
\|U_{N,u}-\mathcal V_{N,u}\|_{L^2(P_u)}\le T_N,
\]

\[
T_N=O_{\beta,K}(\sqrt N[1+\log(2N)]^{3/2}).
\tag{10}
\]

The same statements hold for any finite plane observation. All finite-source endpoint laws are equivalent, so the conditional variance computed under \(s\) has a well-defined version under the other endpoint \(t\).

Combining (5) with centered Cauchy–Schwarz gives the actual opposite-endpoint bound

\[
\boxed{
|P_t(U_{N,s})-P_s(U_{N,s})|
\le T_N\sqrt{e^{\mathfrak D_N(d)}-1}.
}
\tag{11}
\]

This transports the function \(U_{N,s}\); it is not replaced by \(U_{N,t}\). Its reverse counterpart transports \(U_{N,t}\) under \(P_s\).

Put

\[
c_*=\operatorname{sech}^2(6\beta),\qquad
v_N^{\min}=2\beta^2c_*m.
\]

The accepted row lower-variance bound gives \(\mathcal V_{N,u}\ge v_N^{\min}\). Direct Cauchy–Schwarz against the density, using the second norm in (10), gives

\[
\boxed{
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{T_N}{v_N^{\min}}e^{\mathfrak D_N(d)/2}.
}
\tag{12}
\]

A version that keeps the exact matching-law Fisher loss is

\[
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{I_N(s)+T_N\sqrt{e^{\mathfrak D_N(d)}-1}}
{v_N^{\min}},
\qquad I_N(s)\le4L_N,
\tag{13}
\]

where \(L_N=\beta^2[1+(4\pi^2/3)K^2+8K^2\log(2N)]\). This follows from total variance \(P_sU_{N,s}=\mathcal V_{N,s}-I_N(s)\), not equality between conditional and unconditional susceptibility. Equations (11)–(13) hold with the endpoints exchanged as well.

## Explicit cancellation window

For any fixed \(\epsilon>0\), the finite criterion

\[
\eta_N(d)<1,
\qquad
\mathfrak D_N(d)\le(1-\epsilon)\log m
\tag{14}
\]

implies, uniformly in all admissible endpoint amplitudes,

\[
\left|\frac{P_t(U_{N,s})}{\mathcal V_{N,s}}-1\right|,
\quad
\left|\frac{P_s(U_{N,t})}{\mathcal V_{N,t}}-1\right|
=O_{\beta,K}(m^{-\epsilon/2}[1+\log m]^{3/2}).
\tag{15}
\]

For a convenient asymptotic sufficient regime, let

\[
md_N^2\le\gamma\log m,
\qquad
0\le\gamma<\frac1{8\beta^2b^2q^2}.
\tag{16}
\]

Then \(\eta_N(d_N)=O((\log m)^{3/2}/\sqrt m)\to0\), and
\(\mathfrak D_N(d_N)\le[8\beta^2b^2q^2\gamma+o(1)]\log m\).
A fixed positive margin in (14) eventually follows. Thus (15) proves actual endpoint cancellation in this regime, including pairs that approach either saturated amplitude. The bound is relative to the extensive \(\mathcal V_{N,s}\); it is not an absolute logarithmic susceptibility error.

Using the refined order-two budget (8c), the same conclusion holds under \(md_N^2\le\gamma\log m\) for any fixed \(\gamma<1/C_E\). Indeed \(\eta_N(d_N)\to0\) and \(md_N^3=O((\log m)^{3/2}/\sqrt m)\to0\), so \(\widehat{\mathfrak D}_{N,2}\le(C_E\gamma+o(1))\log m\). The exact budget condition (14) is then applied with this permitted replacement.

## Complete-slab consequence

The density theorem (4)–(5) is independent of the observation. For the actual slab \(|z|\le h<N\), with \(h\in\mathbb Z_{\ge0}\), use its conditional susceptibility \(U_{N,h,u}\) and the explicit matching-law constant \(T_{N,h}^{\rm slab}\) from [slab-susceptibility-fluctuation.md](../work/slab-susceptibility-fluctuation.md), equations (4)–(6). The same proof gives

\[
|P_{N,h,t}(U_{N,h,s})-P_{N,h,s}(U_{N,h,s})|
\le T_{N,h}^{\rm slab}\sqrt{e^{\mathfrak D_N(d)}-1},
\]

\[
\boxed{
\left|\frac{P_{N,h,t}(U_{N,h,s})}{\mathcal V_{N,s}}-1\right|
\le\frac{T_{N,h}^{\rm slab}}{v_N^{\min}}
 e^{\mathfrak D_N(d)/2}.
}
\tag{17}
\]

These are again actual endpoint directions. At fixed \(h\), criterion (14) gives the same vanishing rate as (15), with a constant also depending on \(h\). More generally, if

\[
\eta_N(d)<1,
\qquad
8\beta h+\mathfrak D_N(d)\le(1-\epsilon)\log m,
\tag{18}
\]

then the accepted slab constant is at most
\(C_{\beta,K}e^{4\beta h}\sqrt m[1+\log m]^{3/2}\)
for all sufficiently large \(N\) in this regime. Substitution in (17) gives the rate in (15). Indeed (18) forces \(h=O_\beta(\log m)\), so the remaining Fisher and score-moment terms in that accepted constant have at most this displayed size. No polynomial-in-thickness bound outside this regime is claimed.

## Scope and review

This result reaches the previously unestimated opposite uniform endpoint through a controlled actual density. It pays an extensive source-length exponent \(\mathfrak D_N(d)=O(Nd^2)\) in its smallness range. Consequently its amplitude window is smaller than the earlier sufficient endpoint-entropy window; these statements must not be advertised as an entropy improvement, fixed-strength endpoint comparison, or homogeneous infinite-line density.

The existing mixed-source transport allows fixed admissible amplitude differences under a different law. That direction is distinct from (11), (12), and (17). The actual conditional susceptibility is kept under its defining endpoint throughout, and the full three-dimensional critical bulk limit remains unresolved.

The weighted outward covariance estimate, plane and slab matching-law fluctuation, and finite-source canonical identities are established inputs. The new steps are the explicit finite-row operator norm, the quantitative endpoint moment bound with saturated amplitudes allowed, and its opposite-endpoint susceptibility application. The [independent actual-file review](endpoint-density-susceptibility-transfer-review.md) passed all equations (1)–(18), followed by a separate actual-file audit of the variance refinement (8a)–(8c), without correction. The source author read that complete review. The source stage changed only this message note, with no navigation file, numerical scan, or commit.

The complete proof is now retained as the D-labeled part of [the consolidated endpoint susceptibility theorem](../work/endpoint-susceptibility-transfer.md#endpoint-density-refinement), whose leading E-labeled part gives the separately reviewed stronger entropy transport. The author read the complete actual canonical file and checked mathematical retention, equation mapping, shared harmonic notation, and relative links; the coordinating lattice-response author also read and reconstructed that complete file without correction. Its [independent actual-canonical review](endpoint-susceptibility-transfer-review.md) subsequently passed the full consolidated file without correction, and the author read that complete report. This backlink changes no source equation or proof.
