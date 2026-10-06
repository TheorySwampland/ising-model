# Independent review of the actual pair Palm signed-flow identity

Date: 2026-10-06 UTC. Reviewer: interaction branch, unit 3.3.2, batch 15.

## 1. Frozen object and conclusion

The reviewed core is the complete 464-line manuscript
/workspace/scratch/721cd34a7607/batch15-radial-pair-palm-signed-flow.md,
27,101 bytes, SHA256
ff43be15e5dd8508417cbac247e5cdd2ebb1ffaa830f1b00af80658a11a9627c,
Git blob 911cc59ae34301203cd4ed34d19d7468aba3aab6.
The author incorporated this review's cylinder-test precision and froze the final object at the same path: 28,218 bytes, 466 lines, SHA256
a07afb6222807a51e336c6f5faf2f1fb11c0cf9e13878f827fc48acde720c2f3,
Git blob 201495cc415022cb4c2ef8d9d768270151648749.
The complete core and final added precision were read. RP6–RP22 were reconstructed analytically. The author file was not edited by this reviewer.

**Verdict.** The finite measure identity, complete occurrence normalization, positive nonroot remainder, exact radial centering, and stated logarithmically integrable error are valid with their stated scope. The identity preserves the original ordered list, the selected index, and the complete integer total. It does not preserve arbitrary tests of the two separately colored currents and does not allow an original test to depend on the new auxiliary partner index. The residual covariance remains unestimated. The cylinder-test/monotone-class extension in §7 below makes the infinite-state full-total scope precise without an additional quantitative theorem.

The original fixed-power, full all-mesh, non-Gaussian conformal-field proposition remains open.

## 2. Sources actually adopted and read scope

All repository sources are pinned to checkpoint
6a427f00b537682e2eef2cadf3c0a1dd7f38467f; own previous publication is
b4652859f56093cb4059b90b97d005c819f54763.

| Source | Exact identity | Review scope |
|---|---|---|
| Peer 3.3.3, work/odd-source-total-current-mixing.md | blob d70cd8ba867c3f3d3dfe48806d13d7bb811eb8d4; 22,182 bytes; SHA256 5a104281b49128123dadf5cd230ae96f5a27a9b92dfcad7b31d4bae1fc9765b1 | Read through line 470. The complete finite mixture and inverse-tilt proofs in §§1–3 are adopted and reconstructed. Later mixing conclusions are not premises of this review. |
| Peer 3.3.3, work/source-multiplicity-response.md | blob ed714c80d02efcaac1d3136261465a64e5869dd6; 32,428 bytes; SHA256 83cfc2665a842569385795222eadc4c953f85aefef10040ec3e039db519be5b3 | Read §§1–2 through their complete finite switching/first-entry proof, and the start of §3. Only that finite proof is adopted. |
| Own work/even-taylor-surplus-radial-flow.md | blob 28b161dd43477f536cfc5578db0b4604735b5a46; 24,232 bytes; SHA256 cefcb17213ebd8083e97e9e5b95faa2f900c25fbb083cbbd4021d4314481c1b9 | Complete §§1–5 and §7 read; ES4–ES15 and ES21–ES23 reconstructed. The later scalar root-product discussion is not a premise. |
| Own work/marked-source-local-comparison.md | blob ebc87fe90cb5138ab45c9da8ae18ecc71472cfb9; 23,870 bytes; SHA256 c5e167eac6d5cfc1e9c774eef749e18ae834041f5a0e657585dede49d8663f96 | Complete 457-line manuscript read. The raw normalization, Gaussian bounds, and ML39–ML42 are the inputs used here. |
| Own work/review-concurrent-odd-source-deficit.md | blob 20260d5334b83c438235f3477fc87ceefb206cfc; 32,787 bytes; SHA256 2cd100981709e5d18e94a398191aa8134466ab4ce4268ca78e39bbae592dd16e | §§1–2.1 and §§6–7 read. Its middle annular proof is not certified here. The full odd series required for RP14–RP15 is independently derived below, so this partial reading introduces no uninspected annular premise. |

The fixed-version primary sources were also reopened: Aizenman–Duminil-Copin,
[arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), §3.1–3.2 and Appendix A, for current weights, switching, pairing, and GKS; and Panis,
[arXiv:2406.15243v1](https://arxiv.org/html/2406.15243v1), §2.1 and Theorem 2.4, for the prescribed current conventions and qualitative fixed-source framework. No four-dimensional quantitative conclusion enters RP6–RP22. The author's three-port and deleted-domain inspirations are not premises of this reconstruction.

## 3. Occurrence-level identity and its exact scope

Work first on a finite connected graph with positive couplings. Fix a root \(u\) and an odd ordered list \(p_1,\ldots,p_r\), avoiding a window \(B\) containing \(u\). Positions can repeat, but indices remain distinct. Put \(A_u=\{u\}\triangle A(\mathbf p)\), \(F_u=g_{A_u}\), and let \(\nu_u\) be the law of the total of a vacuum current and an \(A_u\)-current.

Every total component has even source parity. The component of \(u\) therefore contains an odd positive number \(K_u\) of the remaining occurrences. Repeated positions contribute their multiplicity to this count; cancellation in the source set does not delete those occurrences.

For index \(i\), let \(h_i=g_{A(\mathbf p\setminus i)}\) and let \(\gamma_{u,i}\) be the total law of independent currents with boundaries \(up_i\) and \(A(\mathbf p\setminus i)\). Ordinary switching gives, for every bounded function \(T\) of the total,
\[
G_{up_i}h_i E_{\gamma_{u,i}}T
=F_uE_{\nu_u}[T\,1_{\{u\leftrightarrow p_i\}}].
\]
No test of the separate colors was switched. Sum over indices:
\[
S_u:=\sum_iG_{up_i}h_i=F_uE_{\nu_u}K_u,\qquad
\sum_i\frac{G_{up_i}h_i}{S_u}\gamma_{u,i}
=\frac{K_u}{E_{\nu_u}K_u}\nu_u.
\]
This verifies RP6, including its normalizer.

Let \(M_B\) count occurrences in nonroot original components meeting \(B\). Every such component has even occurrence count. Wiring the window merges precisely the original components meeting it, so
\[
\widehat K_B=K_u+M_B.
\]
Because all occurrences are outside \(B\), whether an occurrence reaches \(B\) is determined by a first-entry path using only crossing and exterior edges. Thus \(\widehat K_B^{-1}\) is an original exterior-total observable.

The right side of RP8, divided by \(F_u\), is exactly
\[
E_{\nu_u}\!\left[
\left\{K_u(1-\widehat K_B^{-1})
-M_B\widehat K_B^{-1}\right\}T\right]
=E_{\nu_u}[(K_u-1)T].
\]
The remainder is positive on positive tests, and its denominator is at least one. This is a measure identity; no assumption that wiring preserves surplus is used.

## 4. Root-excluded two-switch estimate with collisions

Fix \(y\notin\{u,p_1,\ldots,p_r\}\). For a chosen occurrence \(i\), switch \(y,p_i\) while retaining the total event \(y\not\leftrightarrow u\). The second current then has source set
\[
E_i=\{u,y\}\triangle A(\mathbf p\setminus i).
\]
Both \(u,y\) survive in this source set. Its component containing \(y\) avoids \(u\), and hence contains another surviving source position represented by a remaining index \(j\ne i\). A union bound over such indices is valid even when several indices share a position.

After this deterministic source-parity implication, add a fresh vacuum current only to upper-bound each event \(y\leftrightarrow p_j\) in that second current. Switching again gives the coefficient
\[
\frac{G_{yp_i}g_{E_i}}{F_u}\,
\frac{G_{yp_j}g_{\{u\}\triangle
A(\mathbf p\setminus\{i,j\})}}{g_{E_i}}.
\]
The intermediate \(g_{E_i}\) cancels. Summing ordered \(i,j\) gives twice the unordered sum. This proves RP9 exactly. When \(p_i=p_j\), the double toggle disappears from the residual source set, as required; \(i,j\) still supply two distinct occurrence choices. The extra vacuum used in the upper bound never becomes part of the total in RP6–RP8.

For \(B=u+\Lambda_s\), every nonroot marked component meeting \(B\) visits its inner boundary. Each \(y\) there differs from \(u\) and every port because \(s\ge1\) and the far list avoids \(B\). Summing RP9 over boundary vertices overcounts safely and gives RP10.

## 5. Full ordered-list normalization and the odd remainder

The native selected-surplus measure has raw list/current weight
\[
\frac{z^m}{m!}\prod_jf(p_j)\,g_{A(\mathbf p)}
\,d(\mu_0\otimes\mu_{A(\mathbf p)})\,(c_I-2)
\]
and normalizer \(W_f=M_fD_f\). Multiplication by its native coefficient \(D_f\) gives denominator \(M_f\), exactly. Selecting the root index yields \(m/m!=1/(m-1)!\); the remaining list has odd length \(r=m-1\) and \(c_I-2=K_u-1\).

In the comparison probability, the ordered pair has density \(f(u)f(v)G_{uv}/v_f\), the full even spectator list has denominator \(M_f\), and the ordered index pair is uniform among \(m(m-1)\) choices. Thus, for fixed original \((m,\mathbf p,I,J)\), its coefficient after multiplication by \(z^2v_f\) is
\[
\frac{z^m}{m!M_f}\prod_jf(p_j)\,
G_{p_Ip_J}g_{A(\mathbf p\setminus\{I,J\})}.
\]
The identity \((m-2)!m(m-1)=m!\) is the entire factorial conversion. For a test of \((m,\mathbf p,I,\mathsf N)\) independent of \(J\), summing \(J\ne I\) reproduces the original selected record via RP8. This verifies the full RP13a remainder as well as RP12. Arbitrary original list ordering is preserved. Dependence on the newly created \(J\) would invalidate that interpretation and is explicitly excluded.

For the nonroot error, drop the far restriction only after applying the positive boundary estimate. Root selection contributes \(zf(u)/M_f\). At odd order \(r\),
\[
\frac{2\binom r2}{r!}=\frac1{(r-2)!}.
\]
The removed two source weights sum to \(\ell_f(y)^2\); their powers give \(z^2\). The residual odd series is exactly
\[
H_{f,u}(z)=\sum_{\substack{q\ge1\\q\ {\rm odd}}}
\frac{z^q}{q!}\sum_{\mathbf t}\prod_jf(t_j)
g_{\{u\}\triangle A(\mathbf t)}.
\]
This proves RP14 with coefficient \(z^3/M_f\). Pairing the distinguished \(u\) with one of \(2j+1\) occurrences gives
\[
\langle \sigma_uY_f^{2j+1}\rangle
\le(2j+1)!!\,\ell_f(u)v_f^j.
\]
Division by \((2j+1)!\) and summation gives RP15, including the needed extra factor \(z\). No reciprocal estimate for \(H\) is used.

## 6. Centering, signs, and scale exponents

For the final full Gaussian source, differentiate the exact lattice variance. The ordered pair probability satisfies
\[
\sum_{u,v}f_N(u)f_N(v)G(u-v)q_N(u)=k_N.
\]
Consequently \(E_\Pi a_N(u)=0\), independently of the spectator list. There is no finite-source or continuum surrogate centering. Also
\[
\sum_u |a_N(u)|f_N(u)\ell_N(u)
\le2k_N\le C.
\]
The native \(\|\ell_N\|_\infty^2\le C\chi_N/N^3\) estimate and the \(O((1+s)^2)\) boundary size now give
\[
|\mathcal E(a_N)|\le C_Zz^4(1+s)^2\chi_N/N^3.
\]

Substitution into the native far-restricted scale equation changes the sign of the remainder:
\[
\partial_{\log N}\log M_N
=-z^2\operatorname{Cov}_{\Pi}
(a_N,b_{u,s}1_{\mathsf F_{u,d}})
+e^{\rm near}+\mathcal E(a_N).
\]
Thus the author's error sign and centering are correct. Positivity of the remainder kernel does not give a sign to its value on \(a_N\).

Under \(\chi_N\le CN^2\), power radii give errors bounded by constants times
\(N^{3\alpha-3}+N^{2\beta-1}\), apart from smaller terms. These are absolutely integrable in \(dN/N\) for \(\alpha<1\), \(\beta<1/2\), \(\beta\le\alpha\). The logarithmic choices require \(3\delta>1\) and \(2\gamma>1\), exactly as stated. Floors introduce no derivative because the changing events are never differentiated. Integrating the exact scale identity proves RP22 for each fixed \(z>0\).

## 7. Infinite-state passage for full exterior-total tests

All scales, the source cutoff, and each source list are fixed during volume exhaustion. The critical no-infinite-component input concerns the positive support of a two-current union with fixed finite source sets. With that input, record the finitely many components containing marked occurrences. Requiring a recorded component to equal a prescribed finite set is a cylinder event: it asserts internal connectedness and zero counts on its finite edge boundary. These record events have limiting total mass one. Truncating to a finite family gives convergence of bounded functions of this record, including \(K,\widehat K,M_B\) for a fixed window \(B\).

This remains sufficient when a component meeting \(B\) has no marked occurrence: such a component contributes zero to \(M_B\) and \(\widehat K\). One does not need to record every unmarked component globally.

For completeness, start RP12–RP13a in the infinite state with a bounded **cylinder test** of the original integer total, the list, and the selected index. Combine that cylinder with the finite marked-component truncation. The finite-graph identity passes to the limit. Both sides then define finite measures on the countable occurrence record and the countable product of exterior edge-count spaces. Equality on these generating cylinders extends by the monotone-class theorem to every bounded measurable original-total test. This establishes the full-total claim without asserting convergence of an arbitrary nonlocal test along free boxes.

For the pair branches, the fixed-list switching identity itself supplies a useful check: each \(\gamma_{u,i}\) is dominated, on nonnegative total tests, by \(F_u/(G_{up_i}h_i)\) times \(\nu_u\). At a fixed list these positive finite correlation ratios converge. The same component-tightness transfer is therefore compatible with the branch construction.

Only after fixed-source passage is complete is the source cutoff removed at fixed \(N,z,s,d\). Keep the original \(V_N^{-1/2}\); each cutoff has its actual variance \(v_f\le1\). Positive coefficient convergence and the even Gaussian pairing majorant control the complete source order. The full pair distribution has mass one only after its own \(v_f\) normalization; its limiting mass is still one. The absolute root-position majorants in ES5 and RP14 handle the unbounded \(a_N\), and their Gaussian tails vanish. Exact centering is imposed on the final full source, as in RP17, not during cutoff approximation.

## 8. What this proves and what it cannot prove

The result is an exact representation of the actual surplus-selected signed integrand by one explicit pair-position probability, with an absolutely logarithmically integrable nonroot and near-source error. It retains all source occurrences, the entire original selected index record, and the original total.

Independence of the two currents conditional on their sources does not imply independence of a function reading their sum. The mixture identity never says otherwise. After integrating the spectator, pair-current interior/exterior mixing can control a local current observable against an exterior total observable. It gives no bound for the macroscopic source-position factor \(a_N(u)\), whose movement also changes the translated window and the source-conditioned current law. The new representation therefore leaves exactly the signed primitive in RP22 open.

No mathematical executable, graph enumeration, current cutoff, or simulation was run for this review. Byte and hash checks were metadata operations. The review reports a complete analytical reconstruction with the explicit source scopes above.
