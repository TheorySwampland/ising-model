# Symmetric boundary branch handoff

Ising 3.3.9, second batch, 2026-10-09 Asia/Shanghai. Author: symmetric-boundary branch. Read-only source baseline: 74cbd4b46942c393345d1d760e64bcfbc5b38af8. No existing unit file was modified and no commit was created by this branch.

## Delivered result

The complete proof is [wired-response.md](../work/wired-response.md). For a finite region \(A\) containing the entire nonnegative source, let \(B_A=E_A^+M\), \(v_A=E_A^{\mathrm f}M^2\), and let \(m_A^{\mathrm{sw}}\) keep one zero-field ghost for the exterior:

\[
m_A^{\mathrm f}(h)\le m_{\mu_c}(h)\le m_A^{\mathrm{sw}}(h)
\le m_A^{\mathrm f}(h)+B_A\tanh(hB_A).
\]

It follows for every real \(h\) that
\[
0\le\log E_{\mu_c}e^{hM}-\log E_A^{\mathrm f}e^{hM}
\le\log\cosh(hB_A),\qquad
0\le V-v_A\le B_A^2.
\]

The upper graph comparison is proved by increasing auxiliary exterior bonds, with the actual positive source fields fixed, and then contracting the exterior. Original crossing-edge multiplicities survive. The ghost is fair only at zero source field; its tilted distribution is computed explicitly.

The nonlinear error uses Ding–Song–Sun Theorem 1.1 twice. If \(b\) is the plus-boundary field vector and \(m[g]\) is the source mean in the finite internal graph,
\[
q'(h)=\tfrac12(m[b+hw]-m[b-hw])\le m[hw],
\]
\[
0\le\alpha'(h)=\tfrac12(m[hw+b]-m[hw-b])\le m[b]=B_A.
\]
Since \(L_A^{\mathrm{sw}}=e^q\cosh\alpha\), \(\alpha(0)=0\), the advertised response estimate follows. The source theorem explicitly permits the arbitrary background fields here. No GHS step through negative fields and no differentiated generating-function inequality is used.

## Finite certificate and limitation

Either \(U(h)=m_A^{\mathrm{sw}}(h)\), or the weaker fully finite
\(U(h)=m_A^{\mathrm f}(h)+B_A\tanh(hB_A)\), may be inserted into
\[
K_{\mu_c}\ge
\left[\frac6{hU(h)}-\frac6{v h^2}\right]_+,\qquad 0<v\le V.
\]
Using \(v=v_A\) is valid. A critical coupling enclosure can be handled by computing the lower free variance at its lower endpoint and the positive-field wired response at its upper endpoint.

The symmetric wired slope is
\[
V_A^{\mathrm{sw}}=\operatorname{Var}_A^+(M)+B_A^2\ge V.
\]
Hence its purely linear upper tangent supplies no positive certificate. One must retain the actual free/wired nonlinear response or obtain a scale-uniform normalized boundary cost. At fixed proportional distances from the source to the boundary, the same unknown \(N^3b_{\lambda N}^2/\chi_N\) controls \(B_A^2/V_N\). The comparison spends an available boundary bound quadratically but does not prove that bound.

## Source restriction and failed shortcut

If the source is not inside \(A\), contraction gives the ghost field \(hW_{\mathrm{out}}\), which cannot be discarded. For local spin queries, the corrected bound contains
\[
b_A(x)\tanh\{h(W_{\mathrm{out}}+B_A(w|_A))\}.
\]
It can recover the old intercept when the exterior source is large. The manuscript includes an exact single-edge counterexample to removing this ghost field: with unit weights at both vertices, the actual local zero-field slope is \(1+\tanh J\), whereas the incorrectly symmetrized one-site comparator has slope one.

A weak-coupling star family shows the quadratic order cannot be uniformly reduced within the general finite ferromagnetic class. Its limiting source law is \(G+b\tau\), \(G\sim N(0,1)\), \(\tau\) an independent fair sign. The free/wired response difference tends to \(b\tanh(bh)\) and its variance gap tends to \(b^2\). This is an optimality calibration for the comparison class, not a model of the original cubic critical geometry.

## Verification record

The branch added:

- [wired_response.py](../check/wired_response.py);
- [wired-response-check.json](../output/wired-response-check.json).

One targeted run via uv passed exactly:

| Item | Count |
|---|---:|
| Zero-field free, actual and wired comparison | 15 |
| Positive-field source sandwich | 45 |
| Symmetric-mixture derivative identity | 45 |
| Pair of DSS derivative bounds | 45 |
| Exterior-source input rejected | 1 |

All weights and sampled response expressions are rational. The final \(\tanh(hB_A)\) envelope is obtained analytically by integrating the pointwise DSS bound; the checker does not falsely label an irrational tanh evaluation as exact. The graphs include a path, cycle, ladder, cube face and a star with three crossing bonds merging into a parallel quotient edge. These tests address the specific algebra and graph-operation risks, not a critical amplitude or a general theorem by enumeration.

## Source record

- Ding–Song–Sun, arXiv:2107.09243v3: Theorem 1.1, Remark 1.2, Corollary 1.3 and Remark 1.4, the complete finite induction in §2 including Lemma 2.1, and the start of the corollary proof were read. Only Theorem 1.1 is needed for the nonlinear response budget.
- Lebowitz, CMP 35 (1974), 87–92: the working archived author PDF was reached and the relevant GKS/FKG/GHS scope was read. The obsolete unarchived Rutgers path returned 404, and a Grenoble mirror timed out; the archived URL in the manuscript succeeds.
- At the pinned repository baseline, unit 3.3.1's finite wired second-moment section was read from Git blob 1f87808f431124106d803016a70bf63693fd09af. That earlier second-moment comparison is acknowledged.
- Unit 3.3.4's boundary covariance note, Git blob 1891777ef354c4a444e888a54468d2317ee91234, was read. Its quadratic maximal-boundary budget overlaps the zero-field conclusion here. Its candidate lower covariance comparison is not used in the proof.

## Independent preliminary check of the root continuation

During the root's written review, the omitted visible plus sign in WR27 was repaired. A subsequent author pass replaced the informal distance wording before WR23 by the exact requirement \(x+\Lambda_{R_N}\subset A_N\) for every source site, avoiding a boundary-radius off-by-one and fixing the maximum-norm convention. Neither correction changes the core WR3–WR17 proof.

The root proposed a boundary moment transfer as a successor to WR4. The algebra communicated to this branch is valid: by zero-field GKS, every coefficient in \(L_{\mu_c}(h)-L_A^{\mathrm f}(h)\) is nonnegative. Thus
\[
\Delta E M^{2k}
\le (2k)!\,h^{-2k} e^{v_Ah^2/2}
       \{\cosh(hB_A)-1\}.
\]
Using \(\cosh x-1\le(x^2/2)e^{x^2/2}\) and, for \(k\ge2\),
\(h^2=2(k-1)/(v_A+B_A^2)\), gives the claimed finite bounds. In particular
\[
\Delta EM^4\le6e B_A^2(v_A+B_A^2).
\]
If \(\varepsilon=B_A^2/v_A\), \(a=E_A^{\mathrm f}M^4/v_A^2\le3\),
\(r=V/v_A\in[1,1+\varepsilon]\) and \(X=\Delta EM^4/v_A^2\), then
\[
K_{\mu_c}-K_A^{\mathrm f}=a(1-r^{-2})-Xr^{-2}.
\]
Consequently
\[
-6e\varepsilon(1+\varepsilon)
\le K_{\mu_c}-K_A^{\mathrm f}
\le 3\{1-(1+\varepsilon)^{-2}\}.
\]
The proposed absolute bound \(6e\varepsilon(1+\varepsilon)\) follows and can also be capped at two. This preliminary check is of the communicated derivation; a final written root manuscript was not yet present at this handoff. It does not assume monotonicity of either \(K\) or the fourth cumulant.
