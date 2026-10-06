# Independent root review of the Gaussian square sum and native path denominator

Research date: 2026-10-06. This review concerns the complete SC1–SC17 and GP1–GP19 manuscripts produced in batch 12 of the independent Ising 3.3.2 unit. Both manuscripts were read in full. Their source states, Gaussian windows, real scale parameters, slowly varying factors, and Binder normalizations agree.

| Manuscript | Frozen SHA256 |
| --- | --- |
| batch12-amplitude-radial-pointwise-square-convolution.md | 707c0b8387c41bd41a59cb5fc29aac39564347d69bad0c4420520e6b66f735b1 |
| batch12-law-gaussian-rv-native-path-lower-bound.md | 0351a6ab8442be1944fa610164727a8dd41d441520d3f4bea86f6f6297c86e8a |

**Verdict:** both deductions are accepted with their stated Gaussian regular-variation hypothesis and \(\alpha\in[3/2,2)\). No new pointwise asymptotic, fixed amplitude, Binder anchor, or macroscopic law limit follows. No numerical or exact-current checker was run in this review. The root's separate deletion-response argument uses these conclusions only after imposing this hypothesis.

## 1. Common normalization and exact radial mass

Both notes use
\[
w_N(x)=e^{-|x|^2/(2N^2)},\quad
V_N=E(w_N\cdot\sigma)^2,\quad
H_N=\sum_xG(x)e^{-|x|^2/(4N^2)},
\]
\[
\ell_N=(G*w_N)/\sqrt{V_N},\quad
T_N=\sum_xG(x)^2\ell_N(x)^2,\quad
B_N=3-E[(w_N\cdot\sigma)/\sqrt{V_N}]^4.
\tag{RG1}
\]
The square-completion/Poisson factor is \(V_N=\pi^{3/2}N^3H_N(1+O(e^{-cN^2}))\). Hence variance index \(3+\alpha\) gives \(H\) index \(\alpha\). The function \(L(N)=H_N/N^\alpha\) in these two manuscripts is exactly the same positive slowly varying function, not an independently adjustable normalization.

The retained GM radial law is the positive displacement measure
\(\pi_N(x)=G(x)e^{-|x|^2/(4N^2)}/H_N\). Its variable
\(|x|^2/(4N^2)\) converges to a unit-rate Gamma law of shape \(\alpha/2\). For a fixed \(r>0\), the bounded function
\(e^s\mathbf1_{s\le r^2/4}\) has only a limit-law null discontinuity. Its expectation is the unweighted ball mass divided by \(H_N\), and the Gamma integral gives
\[
\frac{M(rN)}{H_N}\longrightarrow
\frac{r^\alpha}{2^\alpha\Gamma(1+\alpha/2)}.
\tag{RG2}
\]
Thus fixed annulus differences carry a positive fraction of \(H_N\). No unjustified removal of the Gaussian on an unbounded set occurs.

## 2. The pointwise comparison and its limitations

MMS implies \(q(|x|_1)\le G(x)\le q(|x|_\infty)\), with \(q(n)=G(ne_1)\) decreasing. Inside \(|x|_\infty\le n/3\), \(G(x)\ge q(n)\) and the Gaussian factor in \(H_n\) has a uniform positive lower bound. Summing \(cn^3\) sites gives \(q(n)\le CH_n/n^3\).

For the converse, the fixed Euclidean annulus
\(\sqrt3n<|x|\le4n\) has mass at least \(cH_n\) by RG2. Every one of its sites has \(|x|_\infty>n\) and therefore \(G(x)\le q(n)\). Its cardinality is at most \(Cn^3\), proving \(q(n)\ge cH_n/n^3\). This lower estimate does not assume rotational covariance or monotonicity in Euclidean radius.

For \(r=|x|_\infty\), \(q(3r)\le G(x)\le q(r)\). Fixed-ratio regular variation, followed by equivalence of the two lattice norms, gives
\[
G(x)\asymp(1+|x|)^{-p}L(1+|x|),\qquad p=3-\alpha.
\tag{RG3}
\]
The finite initial set is harmless because all fixed-site correlations and \(L\) are strictly positive. The proof is only a comparison. It does not force convergence of a pointwise amplitude, remove directional dependence, or make the two comparison constants equal.

## 3. Uniform slow factors and the full Gaussian convolution

The dyadic argument for SC8 is valid over all real radii. The limits for \(H_{2r}/H_r\), together with monotonicity of \(H\) between consecutive dyadic radii, imply for each \(\varepsilon>0\)
\[
\frac{L(r)}{L(N)}
\le C_\varepsilon\max\{(r/N)^\varepsilon,(r/N)^{-\varepsilon}\}
\quad(r,N\ge1).
\tag{RG4}
\]
Continuity and positivity handle the compact initial interval. This supplies both the upper and lower subpower estimates needed to absorb finite head terms.

For \(0<s<3\), the elementary estimate
\[
\sum_y(1+|y|)^{-s}e^{-|x-y|^2/(2N^2)}
\le C_sN^{3-s}(1+|x|/N)^{-s}
\tag{RG5}
\]
is correct. In the far case \(|x|=r>2N\), the part \(|y|\ge r/2\) is bounded by \(Cr^{-s}N^3\), while the remainder is bounded by \(Cr^{3-s}e^{-r^2/(8N^2)}\). Its ratio to \(N^3r^{-s}\) is bounded by \((r/N)^3e^{-(r/N)^2/8}\). In the inner case, a ball of radius \(4N\) and its Gaussian annuli give the stated \(N^{3-s}\) bound. No correlation rearrangement assumption is needed.

Applying RG4–RG5 with \(s=p-\varepsilon,p+\varepsilon\), both in \((0,3)\), proves
\[
(G*w_N)(x)\le C_\varepsilon H_N(1+|x|/N)^{-p+\varepsilon}.
\]
After division by the same \(V_N\), this is
\[
\ell_N(x)^2\le
C_\varepsilon N^{-p}L(N)(1+|x|/N)^{-2p+2\varepsilon}.
\tag{RG6}
\]
In particular there is no extra \(N^\varepsilon\) loss in the inner prefactor. The source remains centered at zero and includes its entire Gaussian tail.

## 4. Shell exponents and the borderline slow sum

For \(1<p<3/2\), choose
\(2\varepsilon<3-2p\) and \(4\varepsilon<4p-3\).
On \(|x|\le N\), the sum of \(G^2\) is bounded by
\[
CL(N)^2N^{2\varepsilon}
\sum_{j\le CN}j^{2-2p-2\varepsilon}
\le CN^{3-2p}L(N)^2.
\]
RG6 supplies the remaining \(N^{-p}L(N)\). On the tail, the shell exponent is \(2-4p+4\varepsilon<-1\); retaining the two factors of \(N\) from the radius ratio gives the same total \(N^{3-3p}L(N)^3\). The three powers of the slow factor have distinct origins: two from \(G^2\), one from the variance-normalized convolution.

At \(p=3/2\), the inner shell exponent is exactly \(-1\). The manuscript correctly keeps
\[
K_L(N)=1+\sum_{j\le\lceil2N\rceil}L(j)^2/j.
\]
It does not replace this by \(L(N)^2\log N\), which is not a consequence of slow variation alone. The tail still converges and contributes \(N^{-3/2}L(N)^3\). Therefore
\[
T_N\le
\begin{cases}
CN^{3-3p}L(N)^3,&1<p<3/2,\\
CN^{-3/2}L(N)\{K_L(N)+L(N)^2\},&p=3/2.
\end{cases}
\tag{RG7}
\]
This independently reproduces SC4–SC5. For a separate actual two-sided pure-power envelope, the same computation yields the endpoint \(\log(2+N)\), because then the slow factor can be omitted. A pure-power comparison alone is not called regular variation.

## 5. Direct native denominator and the random-path audit

The native path manuscript's (4.7), retained with its own full prior review, reads
\[
B_N/2\ge\frac c{N^3}
\sum_{|z|_\infty\le\lfloor\rho N\rfloor}
G(z)\frac{1+|z|_\infty}{1+2\sum_{j\le|z|_\infty}\Gamma(j)},
\qquad\Gamma(j)=q(j).
\tag{RG8}
\]
The factor two is the definition \(B_N=2\delta_N\); it is not a new fourth moment normalization.

The GP proof uses only the upper part of RG3: \(q(j)\le CH_j/j^3\). With \(\alpha<2\), choose \(0<\varepsilon<2-\alpha\) to obtain \(q(j)\le Cj^{\alpha+\varepsilon-3}\). Its exponent is less than \(-1\), so the path denominator is uniformly bounded. A fixed Euclidean annulus \(r_1N<|z|\le r_2N\), with \(0<r_1<r_2<\rho\), lies inside the cube for sufficiently large real \(N\), has \(|z|_\infty\ge r_1N/\sqrt3\), and carries \(cH_N\) mass by RG2. Restriction of the positive sum RG8 yields
\[
B_N\ge cH_N/N^2=cN^{1-p}L(N).
\tag{RG9}
\]
The new lower pointwise comparison is not needed for this shortest route.

The GP manuscript also audits the original probabilistic normalization rather than introducing a surrogate component:

1. The native ordered pairs have law \(w_N(a)w_N(b)G(b-a)/V_N\). The finite set \(|a|_\infty\le N,\ N<|b-a|\le2N\) has probability bounded below uniformly in large \(N\), by RG2 and \(V_N\asymp N^3H_N\). Both endpoints lie in a fixed source-scale ball.
2. The original native component is its odd-edge component. Condition on this record and select one path, then one first vertex in each radius shell. Only the selected initial vertices are required to stay in the deterministic source-scale ball. Their mutual distance is at least their shell-index difference.
3. Only after this selection is the independent augmented component sampled. Its exact one-visit law is \(\ell(x)^2\), and its two-visit bound is \(2G(x,y)\ell(x)\ell(y)\). The source pair density and \(V_{N,\Lambda}\) agree in both experiments. There is no asserted one-visit formula for the native odd component itself.
4. On these query vertices \(\ell(x)^2\asymp H_N/N^3\). The conditional first moment is at least \(cNH_N/N^3\); the second moment is at most the same scale times the bounded path energy. The second-moment inequality gives a hit probability at least \(cH_N/N^2\).
5. The previously adopted native/augmented comparison has \(\theta\le2\delta-\delta^2\le B\). Thus the hit probability is indeed a lower bound on the actual Binder quantity. The proof does not swap which component was augmented.

These statements are proved first on finite free outer cubes. At fixed \(N\), the endpoints and selected query vertices range over finite sets, so their positive lower bounds follow after making that outer cube sufficiently large. The source's \(\ell^1\) tails and finite spin-moment convergence handle \(V_{N,\Lambda}\) and \(B_{N,\Lambda}\). The allowed threshold depends on \(N\). Passing only those moments as the outer cube grows avoids any unjustified uniform finite-size lower bound, exchange of scales, or limit law for a nonlocal infinite component.

## 6. Relative conclusion and remaining obligation

Division of RG7 by RG9 gives the stated
\[
T_N/B_N\le
\begin{cases}
CN^{-2(p-1)}L(N)^2,&1<p<3/2,\\
CN^{-1}\{K_L(N)+L(N)^2\},&p=3/2.
\end{cases}
\tag{RG10}
\]
For the first line, a subpower exponent smaller than \(p-1\) gives a strictly negative power of \(N\). For the second, \(K_L(N)+L(N)^2\le C_\eta N^{2\eta}\) for every \(\eta>0\); choose \(\eta<1/2\). Both are integrable against \(dN/N\). All constants and onset widths are independent of any later bounded positive Taylor parameter \(z\).

The conclusion still permits \(B_N\to0\). It controls no original scale derivative without a separate exact relation between that derivative and the response being estimated. In particular, the amplitude primitive \(\int(k_N-(3+\alpha)/2)\,dN/N\) and the signed surplus-radius primitive are not settled by SC or GP. The endpoint \(\alpha=2\) is excluded from the summable path argument and from this review's accepted relative estimate.

The root has not freshly reread every primary paper behind the retained native-path input. The complete SC and GP manuscripts, their full finite normalizations, and the exact deductions above were read and reconstructed. GP records the law branch's additional primary rereading of the one-/two-visit theorem; the retained own-unit source audit records the earlier adoption. No external theorem is inferred from a manuscript's acceptance label alone.
