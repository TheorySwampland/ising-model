# Independent review of the quadratic-tilt fourth-deficit comparison

**Unit:** Ising 3.3.7. **Batch:** 009. **Reviewer:** radial_spatial009.  
**Date:** 2026-10-09 UTC. **Role:** complete nonparticipant review after author freeze.

## 1. Verdict and the exact result accepted

**PASS for the mathematics, applicability and stated novelty boundary of LYS1–LYS31 in the frozen author packet. No proof revision is required.** One existing checker comment names the kurtosis derivative where the code correctly computes its negative, the deficit derivative; Section 9 records the clarification without changing the frozen source or its execution record.

The accepted statement is about the actual law
\[
dP_s=H_s^{-1}e^{sX^2/2}\,dP_0,\qquad
E_0X^2=1,\quad V_s=E_sX^2,\quad
D_s=3-\frac{E_sX^4}{V_s^2}.
\]
For nonconstant nonnegative Ising sources and \(0<D_0\leq4/3\),
\[
D_s\geq
\frac{D_0}{[1-s(1-r_0)(1-3r_0/2)]^2},
\qquad r_0=\sqrt{D_0/3},\quad 0\leq s\leq1.
\]
The separate barrier for \(D_0\geq4/3\), and the upper bound
\[
D_s\leq\frac{D_0}{(1-s)^2}\qquad(0\leq s<1),
\]
give \(D_1\geq12/25\). The full lower comparison is attained by the displayed actual one-zero probability family, and \(12/25\) is its limiting endpoint infimum. These sharpness assertions are in the expressly defined class of actual probability laws with a Lee–Yang quadratic-tilt path, not in the subclass of finite Ising graphs.

The same inequalities apply to each fixed nonzero nonnegative absolutely summable source in the specified infinite critical free Ising state. In particular they cover every real Gaussian source scale \(N\geq1\). The tilted law has an added rank-one interaction. No positive lower bound for the original \(D_{N,0}\), or conclusion about the original non-Gaussian conformal scaling limit, follows. The full problem in [input/problem.md](../input/problem.md) remains **OPEN**.

## 2. Frozen objects and reading scope

The author freeze was issued at **2026-10-09T10:54:56.394816+00:00** in /tmp/ly009-author-freeze.json. I read all four listed files in full, including every assertion label and historical exploration record in the output. A metadata-only pass at **2026-10-09T11:00:30.501280+00:00** independently matched each byte count, LF count, SHA256 and Git blob against that freeze:

| Object | Bytes | LF | SHA256 | Git blob SHA1 |
|---|---:|---:|---|---|
| [Author proof](lee-yang-spectrum.md) | 24,599 | 401 | 7d0954f9fe2e021f520ad8341ccb4cba5a1d8e2b0462c0d827043fa64c6279ee | 862e7464635531f23ac828e978795f93358b12d3 |
| [Author handoff](../msg/lee-yang-spectrum.md) | 16,952 | 201 | f4842277b9034a50da6c8ac6097e9ff71ffc326cffebec1fe9d0b2202619a22c | 9d58b5bf4d0d9fdf8612f1107c803e67d9a8e252 |
| [Checker source](../check/lee_yang_spectrum.py) | 12,605 | 348 | 78714550f3f98a89efaaad72745e593ce1fa2778f5b7204b37d2f7a5eb3ad8eb | 6e43b4b1918366210ff04a54754bb44b8324d7a4 |
| [Saved output](../check/lee_yang_spectrum.json) | 18,635 | 532 | cfb0f24abce3ced3d62354665a145ae6cfee13659598b743326fc7e13344aa25 | 0b454df736f9b2545101ce3a03774aaaa9744a7b |

The author-freeze metadata itself is 2,108 bytes, 50 LF, SHA256 0518107b1f261346cc0b5175a5db28140c19d1545eec0f361358520fd4e39089. The independent static record is retained at /tmp/ising337-review-ly009-static.json; the identities and its substantive observations are also recorded here, so acceptance does not depend on that scratch copy.

Before this review I had neither read nor contributed to the new Lee–Yang derivation, candidate selection, exploratory program or checker. Root assigned this review only after the author's freeze. I separately authored the radial-spatial branch; that participation does not enter this proof or this independent vote. I read the repository AGENTS.md, own ENTRY.md, input/problem.md and input/README.md in full for batch 009, and did not read AGENTS2.md.

The important own-unit predecessor and its preserved review were also read in full. Section 10 identifies exactly which additional overlap material and primary-source portions were read. No new theorem from another research unit is adopted here.

## 3. Model identification, regularity and the classical product

For \(S=\sum_xw_x\sigma_x\), \(w_x\geq0\), and the fixed original variance \(v=E_0S^2\), expanding the tilt gives
\[
\frac{sS^2}{2v}
=\frac{s}{2v}\sum_xw_x^2
+ \frac{s}{v}\sum_{x<y}w_xw_y\sigma_x\sigma_y.
\]
Thus LYS7 has the correct unordered-pair coefficient \(s w_xw_y/v\). Its diagonal term is constant. There is no moving-variance replacement in the Hamiltonian, and all off-diagonal added couplings are nonnegative. The finite weighted Lee–Yang theorem therefore applies along the entire bounded-source path \(s\geq0\).

For a standardized variable in this law, Newman's product is
\[
M_s(z/\sqrt{V_s})
=e^{g_sz^2/2}\prod_j(1+p_{j,s}z^2/2),
\qquad g_s\geq0,\quad p_{j,s}>0,\quad g_s+\sum_jp_{j,s}=1.
\]
The normalization follows by differentiating twice at zero. For a bounded source the growth bound \(M_s(t)\leq e^{B|t|}\), combined with the product's lower bound \(M_s(t)\geq e^{g_st^2/2}\) on the real axis, also gives \(g_s=0\), though no later inequality needs it.

I checked the actual scope of the product in Newman's original paper: Section 1 states the weighted theorem, and Proposition 2 of Section 2 includes the nonnegative Gaussian coefficient and summability of inverse-square zero locations. The manuscript correctly treats the weighted theorem as a classical input, not as something proved by this batch. The proof review below rederives the coefficients that are used rather than importing an unexamined cumulant convention. The primary source and read scope are listed in Section 10.

The abstract sharpness class has sufficient regularity. If \(H_{1+\epsilon}<\infty\), then for every \(s\leq1\) the tilted law has a strictly positive square-exponential margin. Young's inequality gives an entire mgf of growth at most \(C e^{C'|z|^2}\). The same margin justifies all displayed differentiated moments on the compact interval \(0\leq s\leq1\). Lee–Yang nonvanishing at every such \(s\) is an explicit hypothesis of that class; the proof does not assume that an arbitrary unbounded Lee–Yang law is closed under positive quadratic tilting.

The expansion near zero gives
\[
\kappa_{4,s}/V_s^2=-3\sum_jp_{j,s}^2,\qquad
\kappa_{6,s}/V_s^3=30\sum_jp_{j,s}^3.
\]
The numerical factors follow from the terms \(-p_j^2z^4/8\) and \(p_j^3z^6/24\) in the logarithm. For \(P_k=\sum_jp_j^k\),
\[
P_2^2\leq P_3\sum_jp_j\leq P_3,\qquad
P_3\leq(\sup_jp_j)P_2\leq P_2^{3/2}.
\]
Finite partial sums and monotone convergence justify these bounds without labeling or differentiating the zeros.

The actual-probability bound \(D_s\leq2\) is Jensen applied to \(X^2\); \(D_s\geq0\) follows from the product. Moreover \(D_s>0\) on every path used. For bounded nonconstant sources, equality would make the variable Gaussian, an impossibility. In the abstract class, a Gaussian tilted law, on multiplication by \(e^{-sX^2/2}\), would make the original variance-one law Gaussian. Its \(H_{1+\epsilon}\) is infinite, contradicting the stated hypothesis. All divisions by \(D_s\), \(r_s\) or \(V_s\) are therefore legitimate on the stated domains.

## 4. Independent reconstruction of the moment flow

Differentiation of an expectation under the fixed-coordinate quadratic tilt gives
\[
\frac{d}{ds}E_sF(X)=\frac12\operatorname{Cov}_s(F(X),X^2).
\]
In particular, writing \(m_4=E_sX^4\), \(m_6=E_sX^6\), \(V=E_sX^2\),
\[
V'=\frac12(m_4-V^2),\qquad
m_4'=\frac12(m_6-m_4V).
\]
This directly confirms
\[
V'=V^2+\frac12\kappa_4=V^2(1-D/2).
\]
For the fourth cumulant,
\[
\kappa_4'=m_4'-6VV'
=\frac12m_6-\frac72Vm_4+3V^3
=\frac12\kappa_6+4V\kappa_4.
\]
This checks the factor \(4\) in LYS13 independently of the logarithmic heat equation. The latter also follows by differentiating the normalized mgf, including its subtracted constant \(V_s/2\).

Differentiating the quotient defining \(D\) directly yields
\[
D'
=\frac{m_4^2-\tfrac12Vm_6-\tfrac12m_4V^2}{V^3}.
\]
Substitution of the cumulants reduces this to the exact LYS14 identity
\[
D'=V(2D+D^2-15P_3).
\]
At \(V=1\), twice this derivative is precisely \(2m_4^2-m_6-m_4\), the exploratory program's quantity. Its sign is not assumed by any theorem.

Put \(r=\sqrt{D/3}\), \(\alpha=1/V\), \(b(r)=1-\frac52r+\frac32r^2\), and \(c(r)=1-\frac32r^2\). The upper power-sum inequality gives
\[
r'\geq \frac{r-\frac52r^2+\frac32r^3}{\alpha}
=\frac{rb(r)}{\alpha};
\qquad \alpha'=-c(r).
\]
Since \(\alpha_0=1\), integration gives
\[
\alpha_s=1-s+\frac32\int_0^s r_u^2\,du\geq1-s.
\]
This lower bound is used only where the horizon is at most one. In particular the review does not extrapolate an estimate with \(1-s\) in its denominator through \(s=1\).

## 5. Barrier, quotient cancellation and every endpoint case

### 5.1. The separate \(4/3\) branch

For \(0<r<2/3\), \(b(r)>0\), hence \(r'>0\). A continuous differentiable trajectory cannot cross down into this interval after touching \(2/3\): on any purported connected time interval below \(2/3\) it would be strictly increasing, inconsistent with its left endpoint being \(2/3\). This proves
\[
D_s\geq\min\{D_0,4/3\}
\]
on the whole domain of a bounded-source path. It also settles the initial equality case \(r_0=2/3\). It does not establish global monotonicity for \(D>4/3\).

### 5.2. The denominator in LYS19

Fix \(0<T\leq1\), \(r_0<2/3\). If the path hits \(2/3\) by time \(T\), the preceding barrier is enough because
\[
\frac{r_0}{1-Tb(r_0)}
\leq \frac{r_0}{1-b(r_0)}
=\frac{2}{5-3r_0}\leq\frac23.
\]
This also handles a first hit exactly at the terminal time.

Otherwise \(0<r_s<2/3\) throughout. Let \(\tau=T-s\), and write
\[
r'=\frac{rb}{\alpha}+u,\qquad u\geq0,\qquad
F=\frac{\alpha r}{\alpha-b\tau}.
\]
Here \(0<b<1\) and \(\alpha\geq1-s\geq\tau\). When \(\tau>0\),
\[
\alpha-b\tau\geq(1-b)\tau>0;
\]
at \(\tau=0\), the denominator is \(\alpha_T>0\), since the tilted variance is finite and nonzero. Thus there is no hidden division by \(1-T\), including at \(T=1\).

### 5.3. Independent quotient calculation

Let \(d=\alpha-b\tau\). Using \(\tau'=-1\) and \(\alpha'=-c\), direct differentiation gives
\[
d'=-c+b-b'(r)r'\tau.
\]
After multiplication by \(d^2\), the derivative of \(F\) has numerator
\[
\begin{aligned}
(-cr+\alpha r')(\alpha-b\tau)
-\alpha r(-c+b-b'r'\tau)
&=\alpha^2r'-\alpha rb+crb\tau
 +\alpha\tau r'(rb'-b)\\
&=(\alpha-c\tau)(\alpha r'-rb)\\
&=\alpha(\alpha-c\tau)u.
\end{aligned}
\]
The second equality is exactly \(b-rb'=c\). Because \(c(r)\leq1\) and \(\alpha\geq\tau\), this is nonnegative. This verifies the full sign and denominator content of LYS20 without relying on the checker.

Finally \(F_0=r_0/[1-Tb(r_0)]\) and \(F_T=r_T\), proving the lower comparison. \(T=0\) is equality. \(r_0=2/3\) is covered by the barrier, not by a limiting division. \(r_0>2/3\) is a different branch and is never substituted into this below-barrier argument.

The lower power-sum inequality instead gives
\[
D'\leq V(2D-\tfrac23D^2)\leq2VD.
\]
For \(s<1\), \(V\leq(1-s)^{-1}\); integrating the logarithmic derivative proves LYS4 for every original deficit. At \(s=1\), the lower comparison simplifies by
\[
1-b(r_0)=\frac{r_0}{2}(5-3r_0).
\]
For \(D_0\leq4/3\) it gives \(12/(5-\sqrt{3D_0})^2\). For \(D_0\geq4/3\), that expression is at least \(4/3\) on the allowed interval \(D_0\leq2\), so the minimum in LYS5 correctly records the separate barrier. Its infimum is \(12/25\).

## 6. Crossover and actual-probability sharpness

Let \(\varepsilon=1-s>0\). The identity
\[
1-sb(r_0)=\varepsilon+s(\tfrac52r_0-\tfrac32r_0^2)
\]
turns the established upper and lower bounds into LYS22. Since \(r_0=\sqrt{D_0/3}\), the correction term tends to zero relative to \(\varepsilon\) whenever \(\varepsilon/\sqrt{D_0}\to\infty\). This proves the stated asymptotic for varying as well as fixed \(s<1\). The converse vanishing assertion at fixed \(s\) follows from the barrier. Setting \(\varepsilon=\lambda\sqrt{D_0}\) yields the lower limit \(12/(2\sqrt3\lambda+5)^2\). The \(\lambda=0\) endpoint uses the lower bound directly; the upper bound with \(\lambda^{-2}\) is stated only for \(\lambda>0\). No universal crossover function is deduced.

The one-zero example must be a probability law, not merely an entire product. With \(0<p\leq2/3\), \(g=1-p\),
\[
f_p(x)=\varphi_g(x)
\left(1-\frac{p}{2g}+\frac{px^2}{2g^2}\right)
\]
is nonnegative because \(p\leq2g\). Integration gives mass one. Differentiating the Gaussian mgf twice, or directly integrating, gives
\[
M_p(z)=e^{gz^2/2}(1+pz^2/2),\qquad E_pX^2=g+p=1.
\]
Its original deficit is \(3p^2\).

Under the quadratic tilt, put \(a=1-sg\), \(c=a+ps/2\). Completing the Gaussian exponent gives Gaussian variance \(g/a\), an overall factor \(a^{-1/2}\), and the same nonnegative quadratic polynomial. Its integrated mass is
\[
a^{-1/2}\left(1-\frac{p}{2g}+\frac{p}{2ga}\right)
=\frac{c}{a^{3/2}}.
\]
The same integral with \(e^{zx}\) inserted gives exactly
\[
M_{p,s}(z)=
e^{gz^2/(2a)}\left(1+\frac{pz^2}{2ac}\right).
\]
Thus both the normalization and the claimed Lee–Yang property are actual distributional facts at every \(s\in[0,1]\), where \(a\geq p>0\). Taking any sufficiently small \(\epsilon>0\) with \((1+\epsilon)g<1\) also verifies the square-exponential hypothesis of the abstract comparison class. No uniform choice of \(\epsilon\) as \(p\downarrow0\) is needed for that class.

With \(G=g/a\), \(A=p/(ac)\), the variance is \(V=G+A\), and the single standardized atom satisfies
\[
\frac{A}{V}
=\frac{p}{gc+p}
=\frac{p}{1-s(1-p)(1-3p/2)}.
\]
This is LYS26 and proves equality in LYS3 for every \(p\in(0,2/3]\) and \(s\in[0,1]\). The original deficits range through \((0,4/3]\), as needed for the full sharp lower comparison. At \(p=2/3\) the standardized shape is fixed and \(D_s=4/3\). As \(p\downarrow0\), \(D_1=12/(5-3p)^2\downarrow12/25\). The endpoint infimum need not be attained by a member with positive \(D_0\).

This family was already constructed in the old zero-spectrum note. Its new use is as an exact extremizer for the fourth-deficit flow. Neither manuscript nor review asserts a finite-Ising realization of that family, an optimal finite-Ising constant, or a literature-wide priority claim.

## 7. Fixed-source infinite volume and all real \(N\)

The passage to the original critical free state is ordered correctly. With a finite source fixed, first take the free finite-volume limit. The source is bounded and depends on finitely many spins, so its moments converge. For a nonzero nonnegative source the variance is bounded below by \(\sum_xw_x^2>0\), using the nonnegative two-point correlations.

Next approximate a fixed nonnegative \(w\in\ell^1(\mathbb Z^3)\) by finite support. The deterministic estimate
\[
\left|\sum_xw_x\sigma_x-\sum_{x\in A}w_x\sigma_x\right|
\leq \sum_{x\notin A}w_x
\]
holds for every spin configuration. It gives uniform convergence of the source, all its moments and its entire mgf on compact complex sets. The original variances converge to a strictly positive limit. The normalized source coordinates are therefore also uniformly bounded along each sufficiently advanced approximation.

For \(s\) in a fixed compact interval, the tilt, its differentiated moments and its mgf are uniformly bounded at that fixed source. Their normalizers are strictly positive. Thus finite-volume and source-cutoff tilted moments converge, including the actual \(V_s\) and \(D_s\). Each finite approximant is the ferromagnetic model identified in Section 3. Locally uniform convergence and Hurwitz on the right and left half-planes preserve Lee–Yang nonvanishing; the limiting mgf has value one at zero and cannot be the identically zero alternative. Direct bounded-variable differentiation then proves the same flow in the fixed infinite law.

For \(w=b_N\), \(b_N(x)=e^{-|x|^2/(2N^2)}\), each **real** \(N\geq1\) is admissible: \(b_N\in\ell^1\) and \(b_N(0)=1\). The universal constant does not depend on the fixed-source bounds used to justify the limit. Therefore the conclusion is pointwise for every real \(N\), with a common \(12/25\) floor. No volume limit is exchanged with \(N\to\infty\).

The infinite rank-one term is well defined since
\[
\sum_{x<y}\frac{s b_N(x)b_N(y)}{v_N}
\leq\frac{s}{2v_N}\left(\sum_xb_N(x)\right)^2<\infty.
\]
Its bounded continuous energy gives the stated Radon–Nikodym perturbation of the specified free state. This is a source-dependent, nontranslation-invariant changed law, not a new identification of the critical Gibbs state or its phase boundary.

One last conditional statement in Section 7 can be independently recovered from the product. If the standardized tilted deficits tend to zero, then \(\max_jp_j\leq\sqrt{D_s/3}\to0\). On any fixed complex disk,
\[
\sum_j\left[\log(1+p_jz^2/2)-p_jz^2/2\right]\to0
\]
uniformly, by a quadratic Taylor bound and \(\sum_jp_j^2=D_s/3\). Consequently the mgfs approach \(e^{z^2/2}\) locally uniformly, giving weak and all-moment Gaussian convergence. Thus the claimed fixed-\(s<1\) Gaussian consequence is justified, but its original hypothesis \(D_{N,0}\to0\) remains unproved.

## 8. Nontransfer, signed sources and what survives

The independent-spin obstruction has the right normalization:
\[
X_n=n^{-1/2}\sum_{j=1}^n\varepsilon_j,\qquad
D_{n,0}=2/n,\qquad M_n(z)=\cosh(z/\sqrt n)^n.
\]
The logarithmic Taylor expansion proves locally uniform Gaussian convergence. The \(s=1\) deformation adds each unordered pair coupling \(1/n\). For \(n\geq2\), its original deficit is in the below-barrier regime, so the theorem gives the precise LYS28 lower bound. This proves that a positive limiting tilted amplitude does not force a positive original amplitude, without using a quartic Curie–Weiss limit as a premise.

The convolution identity also has the correct original normalization. If \(Y\sim P_1\) and \(Z\) is independent standard Gaussian, then
\[
\begin{aligned}
f_{Y+Z}(x)
&=\frac1{\sqrt{2\pi}H_1}
\int e^{-(x-y)^2/2}e^{y^2/2}\,dP_0(y)\\
&=\frac{e^{-x^2/2}M_0(x)}{\sqrt{2\pi}H_1}.
\end{aligned}
\]
Hence \((\log f_{Y+Z})''(0)=-1+E_0X^2=0\). This is the same Gaussian transform used in the cited Camia–Jiang–Newman work; the new proof does not need its later limiting-density classification.

For the signed edge example, \(\tanh J=1/2\) gives disagreement probability \(1/4\). Thus \(\sigma_1-\sigma_2\) has masses \(1/8,3/4,1/8\) at \(-2,0,2\), variance one, fourth moment four and deficit \(-1\). Its zero equation is \(\cosh(2z)=-3\), which has no purely imaginary solutions. This verifies the substantive source-positivity restriction and blocks an unqualified extension to signed Schwartz probes.

The following remain outside the accepted theorem: a lower bound for the original two-current, four-physical-source connection probability or \(D_{N,0}\); removal of the rank-one perturbation; monotonicity of \(D_s\) above \(4/3\); a finite-Ising sharpness characterization; a unique crossover law; the original pure-power exponent and normalization; all-mesh field convergence; signed mixed Schwartz moments; full OS/clustering; and Möbius covariance. The author's stopping condition appropriately asks for original spatial information or a genuinely subcritical-tilt witness before reusing an endpoint amplitude as evidence for the target.

## 9. Checker, exploratory data and failures

I statically reviewed the entire checker and output. **No mathematical program, old checker, exploration or new checker was run by this reviewer.** The saved exact run is Python 3.12.14, **10:51:49.287522–10:51:49.314138 UTC**, result **PASS, 225 exact assertions**. Its recorded source hash matches the frozen bytes.

The assertion accounting is consistent with the complete code:

| Group | Scope | Assertions |
|---|---|---:|
| Polynomial algebra | \(b-rb'=c\), the cleared quotient derivative, the fourth-cumulant flow, the raw/spectral deficit flow | 4 |
| Finite Ising | Five graphs, each with uniform and inhomogeneous positive sources; five assertions per source | 50 |
| One-zero family | Twenty rational \(p,s\) states, eight assertions each; four endpoint and five barrier checks | 169 |
| Signed source | Exact edge law and its moments | 2 |
| Total | Exact rational arithmetic | 225 |

The finite graph weights are products of \(1+\tanh(J_e)\sigma_x\sigma_y\), with rational values in \((0,1)\); omitted \(\cosh(J_e)\) factors cancel in normalization. The two source choices generate \(2(2+4+8+16+256)=572\) spin-configuration visits. The signed edge adds four separate visits. The one-zero checks integrate the quadratic Gaussian density by exact Gaussian even moments, so they independently calibrate the claimed variance, fourth and sixth moments before using the product coordinates.

**Nonblocking comment clarification.** In the finite-graph check, the comment immediately before the variable named d_dot_raw says it is the derivative of the normalized fourth moment. The expression actually is
\[
m_4^2-\tfrac12m_6-\tfrac12m_4=D'_0
\]
after variance normalization, the negative of that kurtosis derivative. The subsequent variable names, comparison, labels, saved values and manuscript use \(D'\) consistently and correctly. This review supplies the correct reading. There is no need to alter the frozen executed source or rerun its mathematics to resolve the comment.

The earlier floating exploration is present as source data, not executed by the exact checker. Its seed is 337009, with 1,500 completed samples at each \(n=3,4,5,6,7,8\). The code's positive weights, edge sampling, coupling range, normalization and threshold match the author's description. The output's timestamp **10:35:21.863424 UTC** is created at completion; it is not a separately evidenced start time or runtime. The absence of a value below \(-10^{-7}\) in these 9,000 selected systems has the limited scope stated by the author.

The embedded source string, saved-result string and retained source copy agree byte for byte: **1,172 bytes**, SHA256 **93e03b28118cf39e703fadd2e8e6f6f1c738512f94a2ba2b179bb2ffe47bb9d7**. The saved exploratory output and its retained copy agree with the two-space JSON reconstruction plus final LF: **475 bytes**, SHA256 **db9733c9702a119b551345ad07877e3556af4a55b9b793155bb7c79e5e353825**. The output metadata list comprehension was inspected syntactically; the research computation was not executed. A targeted AST read also confirmed that the retained source's write-text suffix is the single LF code point 10.

There was one reviewer-side **metadata-only** failed attempt: applying ast.literal_eval to the whole output dictionary encountered its list comprehension and raised ValueError before a report was written. The replacement pass parsed the field syntactically and compared the actual saved data. Neither pass imported the checker or called any mathematical function. This is a parsing failure, not an additional research run or failed theorem test.

The author's separate malformed Add File hunk and subsequent successful file materialization are already disclosed in the frozen handoff. This review found no hidden mathematical rerun in the preserved packet. It accepts the reported single-run history with the identified source and output; byte identity alone is not claimed to independently reconstruct an unrecorded execution environment.

## 10. Sources, prior work and adoption boundary

### 10.1. Own-unit sources

| Source | SHA256 | Scope read by this reviewer |
|---|---|---|
| [Old zero-spectrum proof](zero-spectrum.md) | 03d4642c4527d4425f7043c8b98b28e26f67868a94b210ef2ae743a656cb6c8f | Complete 21,399-byte, 333-LF file, including its stopping condition and failed transfer. |
| [Old handoff](../msg/zero-spectrum.md) | ce2b302e936423bd0700f76a27a886ac489a489ce6ae808fea31bd7d822d586e | Complete 3,453-byte, 40-LF file. |
| [Preserved old review](../msg/information-flow.md) | afac79dec34e59f45e7ede7256861174cfd58ecaa048c1aaf1c8445f8bd7fc29 | Complete 7,071-byte, 51-LF file, including the full zero-spectrum review and final domain/provenance addenda. Unrelated information-flow results are not adopted. |
| [Cluster compensation](cluster-compensation.md) | ae434efedafe993276b999b7036d929210940663720b432ec1571e7441e806c3 | Entire relevant Section 4, CC16–CC19, for overlap only. No fresh full-file proof review is claimed. |
| [Mixed response](mixed-response.md) | 590c71df8b985acc80e5f1bc19c362cb4da370976462505150851e186cbe9fc0 | Relevant index/search entries only. No result is used in this proof. |

The old zero-spectrum proof already supplies the canonical coordinates, cumulant identity, heat equation, sharp quadratic-normalizer bounds, normalizer crossover, actual Gaussian-polynomial family and qualitative nontransfer example. I checked the final old proof identity against the preserved review's final addendum. The new quotient comparison and actual standardized-deficit bounds do not depend on the old normalizer estimates. The current author attribution accurately separates those inherited components from LYS14–LYS23.

No other unit's zero-spectrum theorem was reread or newly adopted. Prior peer attributions in the old files are acknowledged as historical provenance. This review does not count those as fresh independent proof votes.

### 10.2. Primary sources freshly read on 2026-10-09 UTC

- **C. M. Newman, 1975, Commun. Math. Phys. 41, 1–9:** [original PDF](https://fig.if.usp.br/~marchett/rg/inequalities-ising-models-field-theories-which-obey-lee-yang-theorem_newman.pdf), [DOI](https://doi.org/10.1007/BF01608542). I read Section 1's full weighted theorem statement and assumptions, and Section 2 through Theorem 7 with its displayed proofs. Proposition 2 supports the canonical product; its Gaussian coefficient sign is explicitly proved. Theorem 3 supplies the coefficient convention. The weighted theorem is itself cited to earlier work by Newman. Later field-construction material appeared in retrieval but is not adopted.
- **F. Camia, J. Jiang and C. M. Newman, Ising model with Curie–Weiss perturbation, arXiv:2111.05146v2:** [specified version](https://arxiv.org/html/2111.05146v2), [journal DOI](https://doi.org/10.1007/s10955-022-02935-1). I read the full main definitions and Theorem 1 statement with hypotheses, Remarks 1–3, Section 2.1 including its Gaussian convolution proof, Section 2.2, and Lemma 3 with equations (43)–(48) and its complete proof. The transform and qualitative non-Gaussian critical-tilt phenomenon are already present. Theorem 1's later classification proof is not imported or counted as fully reviewed.

For both sources, the adopted fact is narrow and identified. The remaining arguments in this report reconstruct the new frozen proof directly. The author makes no literature-wide priority claim for the sharp constant. The root's separate dimensional coupling-norm application is outside this review and receives no independent vote from it.

## 11. Final disposition and files left untouched

Accept the frozen mathematical packet at the identities in Section 2. Record the small checker-comment sign clarification from Section 9 alongside it. Preserve the existing exact run and historical exploration; no new computation is needed to support this verdict.

Only this review and its assigned [handoff](../msg/review-lee-yang-spectrum.md), plus reviewer metadata in /tmp, were written for this review. The four author files, other concurrent branch results, old unit files and all other units were left untouched. No git or forum action was taken.
