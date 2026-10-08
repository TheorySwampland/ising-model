# Zero-mechanism investigation and handoff

Ising 3.3.9. Date: 2026-10-09, Asia/Shanghai. Agent: `zero_mechanism`. Read-only baseline: `27f594bc58edea146ca5e5fe31786d3809807ef5`. The complete own-unit entry and both input files were read before research. No other unit was modified and no publication action was taken by this agent.

## Accepted work

The independently derived optimizer and full proof review are recorded in [review-real-response.md](../work/review-real-response.md). The main mathematical finding of this subtask is the exact response comparison

\[
m(h)\ge\frac{Vh}{1+Dh^2/(6V)},\qquad m(h)\le B+Ch,
\]

\[
D\ge\frac{24x_r^3}{(1+x_r)^4}\frac{V^3}{B^2},\qquad
x_r=\frac{3-\sqrt{1+8r}}{1+\sqrt{1+8r}},\quad r=C/V<1.
\]

The root and real-response researcher independently developed the original-model application. The complete draft was subsequently reviewed, including finite free local covariance in the slope, positive-boundary comparison before GHS, fixed-source outer exhaustion, scale choice, and the six-pair separation budget. No mathematical correction was required. A wording qualification was communicated: “optimized coefficient” is safer than claiming sharpness for actual Ising laws.

The finite-response certificate with a lower variance v was also checked:

\[
\frac D{V^2}\ge\left[\frac6{hU(h)}-\frac6{vh^2}\right]_+,
\qquad 0<v\le V,\quad m(h)\le U(h).
\]

It uses finite computable inputs without replacing the unknown infinite variance by v. The detailed review gives its normalized and raw first-zero consequences.

## Candidate abandoned as already covered

An initial attempt combined bounded support with the canonical product to obtain a stronger finite-scale fourth-defect bound than the baseline `R_1<=2W/sqrt(V)`. Direct response optimization gives `D>=3V^3/(2W^2)`. Before claiming it as new, the root researcher identified the already stronger pinned-GHS inequality `D>=2V^3/W^2` in unit 3.3.1. The actual peer proof in `magnetic-resolvent-defect-persistence.md`, Section 4, was read; the candidate was not pursued as progress.

The previously established heat-flow/critical quadratic tilt in unit 3.3.7's `zero-spectrum.md` was also read. Its critical exponential-moment certificate is quantitatively equivalent to the existing fourth deficit, so it was not repackaged as an independent positive amplitude.

## First-zero covariance-cone exploration

The baseline `first-zero-covariance-cone.md`, `cactus-zero-response.md`, and `cube-zero-response.md` identify a stronger spatial complex-field candidate. With finite covariance G, Q=G inverse, first radial zero theta, and `b=-grad F(theta)>0`, it asks whether

\[
Qb\ge\operatorname{diag}(\sin^2\theta)b
\]

holds on general ferromagnetic graphs. The peer proof covers trees and cacti; the uniformly coupled eight-site cube has an exact certificate for sources on at most three sites. The three-source cone is equivalent to `-Q U_4(.,a,b,c)>=0` on a fixed finite graph. It cannot be extended to every later zero even on a three-site path.

Two exploratory finite enumerations were run to seek a counterexample. These were floating-point searches, not exact inequality certificates:

1. Seed 3099, graph sizes/trial counts `(4,100),(5,200),(6,300),(7,300),(8,250),(9,100),(10,50)`. Every nearest consecutive pair in the vertex ordering was included; every other pair was included independently with probability 0.35. Included couplings were independent uniform values in `[0.02,0.8]`. All spin configurations were enumerated to compute G and every distinct-triple fourth moment. The minimum of `-G^{-1}U_4(.,a,b,c)` was never below `-1e-8`; observed negative minima were only of order `3e-14` or less.
2. Seed 90339, graph sizes/trial counts `(4,200),(5,200),(6,200),(7,200),(8,300),(10,200),(12,50)`. Consecutive pairs were included and other pairs had probability 0.4; couplings were uniform in `[0.01,0.7]`; source coefficients were `exp(U[-3,2])`. Spin enumeration evaluated the radial characteristic function on 257 points from zero to `pi/(2 max(w))`, followed by a bracketing root solver in the first sampled sign-change interval. The minimum coordinate ratio of `[G^{-1}b-diag(sin^2(theta))b]/b` was not below `-1e-7`; observed negative minima were of roundoff order, while the 12-site trials had positive minima.

The search did not locate a counterexample. It also did not prove that a coarse sign grid can never miss an earlier pair of zeros, so it is retained strictly as heuristic candidate testing. The numerical routines and arrays were temporary; their output was not used by the accepted magnetic theorem. The graph/sample recipe and thresholds above specify what was actually checked. No claim concerning all finite graphs, all positive couplings, or the original three-dimensional critical lattice follows.

Even a proof of the first-zero cone would give only a mixture of covariance response profiles. The peer note explains that it does not bound the centered first-zero drift by a summable quantity, and gives no control of higher zeros. In view of that remaining scale gap, the root redirected this subtask to the independent review rather than increasing the finite search.

## Remaining obligation

The established magnetic comparison leaves the boundary-to-bulk amplitude

\[
a_{N,R}=W_Nb_R/\sqrt{V_N}
\]

uncontrolled at radii where the local slope fraction remains below one. The new finite bound exposes that missing quantity; it does not prove a nonzero limiting fourth defect. Qualitative amplification over the single-pin bound is also available from earlier native-capacity work, according to the root's source comparison. The independent real-field mechanism should therefore be reported with its explicit boundary coefficient and finite computable certificate, without a claim of global rate dominance or a solved original problem.

## Follow-up: fixed-fraction radius on many scales

The root researcher proposed the following gain-counting argument. It was independently checked after the first handoff; all constants and endpoints are valid with the qualifications below. A further extension from geometric sample points to real logarithmic intervals was derived during this review.

For a fixed smooth nonnegative source, retain the proven comparison, uniform for sufficiently large real N,

\[
r_R(w_N)\le K_f\frac{\chi_R}{\chi_N},\qquad K_f\ge1,
\]

and the exact-model inputs

\[
\chi_N\ge cN^{4/3},\qquad
\frac{\chi_L}{L^2}\le C_{\rm IR}\frac{\chi_K}{K^2}
\quad(L\ge K\ge1),\qquad C_{\rm IR}\ge1.
\tag{G1}
\]

Here `chi_N=chi_floor(N)` for real N; the comparison (G1) itself is applied only at integer geometric scales. Enlarge the fixed constants to be at least one. Choose an integer m>=1 such that

\[
a_m=\frac43m\log2>L_f:=\log(2K_f),
\qquad U_m=2m\log2+\log C_{\rm IR}.
\]

Let `q=2^m`, fix a sufficiently large integer initial scale `N_0`, and set `N_j=N_0 q^j`. The initial scale can be a power of q; only integrality and applicability of the source bound are required. Define

\[
u_j=\log\chi_{N_j}-\log\chi_{N_{j-1}},
\qquad \mathcal G=\{j\ge1:u_j\ge L_f\}.
\]

Covariance nonnegativity makes chi nondecreasing, while (G1) gives `0<=u_j<=U_m`. The lower bound in (G1) gives

\[
\sum_{j=1}^n u_j\ge a_mn+C_0,
\qquad C_0=\log c+\tfrac43\log N_0-\log\chi_{N_0}.
\]

Writing `g_n=|G intersect {1,...,n}|`, the strict inequality `u_j<L_f` at a bad j is safely weakened to `u_j<=L_f`. Hence

\[
a_mn+C_0\le nL_f+g_n(U_m-L_f),
\]

\[
\boxed{\quad
\liminf_{n\to\infty}\frac{g_n}{n}
\ge\delta_m:=\frac{a_m-L_f}{U_m-L_f}>0.
\quad}
\tag{G2}
\]

The denominator is positive because `U_m>a_m>L_f`. Equality at the gain threshold counts as good and poses no issue. An arbitrary finite initial exclusion leaves the density unchanged. The strict choice `a_m>L_f` is necessary for the stated positive lower bound; equality would only give zero.

At each good j, `chi_Nj/chi_N(j-1)>=2K_f`. Therefore, with the fixed fraction `lambda=q^(-1)`, the radius `R_j=lambda N_j=N_(j-1)` satisfies `r_Rj(w_Nj)<=1/2`. This is an unconditional original-model susceptibility gap at a fixed macroscopic fraction of the source radius, along a set of positive lower density in the geometric index.

### Real-scale interval extension

No continuity of the field or interpolation of spin sums is needed to enlarge that set. Use the smaller fixed fraction `lambda_*=q^(-2)`. If j is good and

\[
N_j\le N\le N_{j+1},\qquad R=\lfloor\lambda_*N\rfloor,
\]

then `R<=N_(j-1)` and `chi_N>=chi_Nj`. Thus

\[
r_{\lfloor\lambda_*N\rfloor}(w_N)
\le K_f\frac{\chi_{N_{j-1}}}{\chi_{N_j}}\le\frac12.
\tag{G3}
\]

Let E be the union of the intervals `[N_j,N_(j+1)]` over good j. These intervals each have logarithmic length `log q`, and their interiors are disjoint. For a general cutoff T between `N_n` and `N_(n+1)`, counting the completed intervals yields

\[
\boxed{\quad
\liminf_{T\to\infty}\frac1{\log T}
\int_{N_0}^{T}\mathbf1_E(N)\,\frac{dN}{N}
\ge\delta_m.
\quad}
\tag{G4}
\]

The single last incomplete interval changes the count by at most one. Equations (G3)–(G4) give a positive lower logarithmic-density set among real scales, not an eventual all-scale assertion.

Moreover `delta_m` increases to `2/3` as m tends to infinity: differentiate its rational expression in m, whose derivative has numerator `(4/3)log(2)log C_IR+(2/3)log(2)L_f>0`. Therefore for each prescribed `eta<2/3`, some sufficiently small fixed `lambda_*` gives a susceptibility gap on a real-scale set of lower logarithmic density at least eta. The available strict refinement `chi_N/N^(4/3)->infinity` does not by itself improve the limiting numerical guarantee, since the extra logarithmic growth can be sublinear in `log N`.

The density statement does not bound the length of every gap in logarithmic scale. Nor does it establish a whole-field limit. If an independently proved boundary estimate bounds `W_N b_floor(lambda_*N)/sqrt(V_N)` on an infinite subset of E, the real-response theorem produces a non-Gaussian subsequence; if a common full field limit has separately been proved, that same subsequence certifies its non-Gaussianity. These are conditional consequences only.

### Power-counting correction to the preferred radius

Suppose, only for a consistency check, that

\[
\chi_N\asymp N^{3-2\Delta},\qquad b_R\asymp R^{-\Delta}.
\]

At the earlier adaptive radius `R_N~sqrt(chi_N)`,

\[
\frac{b_{R_N}^2}{\chi_N/N^3}
\asymp N^{\Delta(2\Delta-1)}.
\tag{G5}
\]

For every `Delta>1/2`, this diverges. Thus the sufficient missing condition `b_RN^2<=C chi_N/N^3` at the adaptive radius is stronger than the expected interacting power counting under these simultaneous hypotheses. It remains a mathematically sufficient condition but is not the natural scale-matched target.

At a fixed fraction `R=lambda N`, the same ratio is instead of constant order `lambda^(-2Delta)`. The gain-counting lemma makes such a radius available on many scales without presuming a covariance exponent. This is the reason for the pivot to fixed-fraction radii; it does not establish the boundary power law used in this diagnostic.

### Prior scope and source

This is an elementary specialization of a known regular-scale mechanism, not a new general principle. A fresh primary-source read located Aizenman–Duminil-Copin, [arXiv:1912.07973v4](https://arxiv.org/html/1912.07973v4), Section 5.6, Definition 5.11 and Theorem 5.12. Its proof uses accumulated susceptibility growth and an upper scale comparison to obtain many scales obeying (5.53); property P4 is a susceptibility gain. That theorem applies for d>2, including three dimensions. The arbitrary prescribed gain `2K_f`, explicit density from the `4/3` lower exponent, and its application to the finite-source magnetic slope are the interfaces retained here. The neighboring all-scale geometric or mixing conclusions from the four-dimensional part of that paper are not imported.

The exact all-ratio input is Theorem 5.6, (5.24), of the same paper, with its fixed beta factor absorbed into `C_IR`; this passage was reopened and checked directly. The proof of the `4/3` bound was read completely in the baseline unit's `susceptibility-bound.md`, together with its `susceptibility-growth-refinement.md`. Its primary input was reopened in Duminil-Copin–Panis, [arXiv:2404.05700v2](https://arxiv.org/html/2404.05700v2), Theorem 1.3, (1.13); the source's statement is the original near-critical/free-state two-point inequality, not a claimed closed-form 3D power law.

Local searches over the downloaded research snapshot found related susceptibility comparisons, but no exact pre-existing source-slope density statement. Three GitHub connector searches for `good scales`, `positive density`, and `susceptibility ratio` returned no results. This is limited duplicate detection and is not evidence that the whole repository or literature lacks the statement. The primary regular-scale overlap above must be acknowledged in the root's scale note.
