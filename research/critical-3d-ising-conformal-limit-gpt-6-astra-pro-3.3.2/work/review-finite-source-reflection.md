# Independent review of finite-source reflection and the sharper native history bound

Reviewer: amplitude_batch16, independent unit 3.3.2. Date: 2026-10-06 UTC.

Reviewed complete manuscript: /workspace/scratch/721cd34a7607/batch16-interaction-finite-source-reflection.md, all FS1--FS9 and prose. Frozen bytes: 14,914; lines: 203; SHA256: 8422b3cfbf5c4cfa8509d2b07df42532cd70b2ac908ea45993c898855bf2d9f6; computed Git blob: 207a91319558ecd1649a76ff00b66a2aed282528.

**Verdict: pass.** The supplement strictly improves the already reviewed NH estimate and retains its native sampled-past law, complete future revealed-record scope, and count-dependent erasing rules. No mathematical correction is required. The original RD/NH bytes remain unchanged.

## 1. The transformed folded event is automatic

The finite plane passes through lattice vertices. Nearest-neighbor edges therefore cannot connect the two strict half-spaces without meeting the plane. The finite graph is reflection invariant, mirrored couplings agree, and every source of the original even set \(A\) lies strictly on the root's side. These hypotheses are all required by the general DCP Lemma 2.3 application and are stated in FS2.

Keep plane counts fixed, and fix a labeled folded multigraph. The binomial current-factorial identity makes its half-color assignments equiprobable at a common unnormalized weight. Exchanging colors along a deterministic folded strand path from \(x\) to the plane toggles the full source set by \(\{x,\theta x\}\). Its plane endpoint changes parity once in each half and hence not in the unfolded total. The chosen path and folded graph are preserved, so this is an involution.

Put \(b=\theta x\). The switched source set is \(A\triangle\{x,b\}\). Since all original sources are strictly on the left, \(b\) is its **unique** source strictly on the right. The finite current component containing \(b\) has an even number of sources. It must therefore contain another source on the left. The part of a \(b\)-to-left path before its first plane hit reflects to an \(x\)-to-plane folded path. Thus the switched folded-hit event has probability one whenever its source partition is nonzero.

This verifies the exact equality

\[
Z_\Omega^A[x\leftrightarrow H\text{ in the folded graph}]
=Z_\Omega^{A\triangle\{x,b\}}.
\tag{FA1}
\]

It is stronger than merely retaining the folded-hit indicator on the switched side. It remains true if \(x\notin A\), if \(A=\varnothing\), and if a disconnected finite graph makes the relevant partition zero. The new left set \(A\triangle\{x\}\) has odd cardinality and cannot be empty; no one-source finite component is being inserted.

## 2. The finite-source arm passage is valid

For each face of \(\Lambda_R\), the event that an original positive-support path first reaches that face before any other cube-boundary site is a finite-edge cylinder. The path is confined to the cube until that hit, lies on the origin's side of that plane, and is contained in the folded support.

Apply FA1 separately in an exhaustion symmetric about that one plane. At fixed \(A,R\), divide by the native vacuum partition and take the finite-cylinder limit. This gives the corresponding source-correlation upper bound. Taking the union over the six faces only in the common infinite free state proves FS3.

No finite box with incompatible symmetries is required, and no unbounded folded-plane event is passed through weak convergence. The source set may change with \(R\) in a later application because the resulting inequality has explicit constants independent of that set; it is held fixed during each individual exhaustion.

## 3. One-mark pairing supplies the right source cost

For an odd finite set \(U\) and a mark \(b\notin U\), a finite current with sources \(U\cup\{b\}\), together with a vacuum current, connects \(b\) to at least one point of \(U\). A union bound over those points and finite switching give

\[
g_{U\cup\{b\}}
\le\sum_{v\in U}G(b,v)g_{U\setminus\{v\}}.
\tag{FA2}
\]

The switched \(bv\)-source current itself forces its pair connection, so no residual connectivity indicator or denominator is omitted. The auxiliary vacuum proves this finite spin-correlation inequality only; it does not change the one-current arm law in FS3.

Take \(U=A\triangle\{0\}\). It is a set of odd cardinality in \(\Lambda_n\); each reflected point \(b=\pm2Re_i\) is outside it. Every distance \(\|b-v\|_\infty\) is at least \(2R-n\), and every remaining even correlation lies in \([0,1]\). The native infrared bound gives

\[
g_A\mu^A(0\leftrightarrow\partial\Lambda_R)
\le\frac{6C_{\rm IR}|A\triangle\{0\}|}{1+2R-n}.
\tag{FA3}
\]

The source weight \(g_A\) remains on the left throughout. There is no reciprocal of a small multi-source correlation and no current theorem with a uniform source-cardinality hypothesis.

## 4. The actual history average retains the binomial weights

The already reviewed NH12--NH18 establish, with the actual original past probabilities,

\[
\mathcal E
\le(J+2)\sum_{uv\in K_0}(S_u+S_v),\qquad
S_u\le\sum_{F\subset K_0}t^{|F|}
 g_{A(u,F)}\mu^{A(u,F)}(0\xleftrightarrow{\rm odd}\Lambda_R^c).
\tag{FA4}
\]

Here \(A(u,F)=\{0\}\triangle\{u\}\triangle\partial F\). The first-exit endpoint has already canceled from that source boundary through exact prefix concatenation. The inverse near-history amplitude canceled earlier against the native weight; it is not reintroduced by FA3.

For this exact source set,

\[
A(u,F)\triangle\{0\}=\{u\}\triangle\partial F,\qquad
|\{u\}\triangle\partial F|\le1+2|F|.
\tag{FA5}
\]

Odd exit is bounded by positive-support first hit. Insert FA3 into FA4, keeping \(t^{|F|}\). The coefficient sums exactly:

\[
\sum_{F\subset K_0}t^{|F|}(1+2|F|)
=(1+t)^m+2mt(1+t)^{m-1}.
\tag{FA6}
\]

There are \(2m\) endpoint occurrences in the outer edge sum. Thus

\[
\boxed{\mathcal E\le
\min\!\left\{1,\frac{12m(J+2)C_{\rm IR}}{1+2R-n}
\left[(1+t)^m+2mt(1+t)^{m-1}\right]\right\}.}
\tag{FA7}
\]

This is FS1 with every constant and denominator checked. In comparison with NH6 it removes the transport-path factor \(t^{-3n}\), removes the linear path-size factor, and replaces \(2^m\) by \((1+t)^m\) with the stated polynomial prefactor.

The count-dependent choice of \(K_\delta\) remains valid. At fixed \(F\), the refined exact-count first-exit events are disjoint and have precisely the positive masses used in NH17. Dropping their subset restriction then summing gives FA4 unchanged. Since the sampled past is countable and has exactly the same marginal in both comparisons, the joint past-and-future TV is the sum of the conditional future TVs. The joint-law corollary therefore holds without a measurable-selection issue.

## 5. Growth and remaining normalization

For integers \(R>n\), \(1+2R-n\ge R+2\). Thus fixed \(m\) gives \(O(R^{-1})\) uniformly even if the deterministic core's location and enclosing radius \(n<R\) vary with \(R\). This is an averaged statement for a prescribed deterministic candidate set \(K_0\). It does not permit the candidate set to follow an arbitrary random recent edge without paying for the deterministic set of possible locations.

The coefficient is at most \(C\,m(m+1)(1+t)^m/R\). Hence \(m\le c\log R\) gives every power exponent below \(1-c\log(1+t)\), when that number is positive. For a complete cube,
\(|E(\Lambda_n)|=24n^3+24n^2+6n\). The sufficient leading condition becomes

\[
24\log(1+t)c^3<1
\quad\hbox{when }n\le c(\log R)^{1/3}.
\tag{FA8}
\]

The logarithmic polynomial prefactor and the lower powers of \(n\) are \(o(\log R)\), so the strict margin absorbs them.

The restored-edge denominator in NH15 still depends on the particular explored history and erased subset. The proof bounded it below by one before grouping histories into the common finite-source measures. FS5 retains additional local even correlations, but no identity here cancels this history-dependent denominator. Consequently FA7 does not give a useful power-scale-cardinality bound or a summation over all old mesoscopic shells.

This is a limitation of the proved upper bound, not a lower bound on the actual memory error and not an exact Ising counterexample. The fixed pure-power centered variance primitive and the full conformal-limit target remain open.

## 6. Proof provenance

The author proposed the general-source reflected improvement after independently reviewing the original RD/NH manuscripts. This reviewer separately checked the unique-right-source argument and all subsequent source and constant calculations before reading the author's completed FS draft. The final draft was then read in full.

The complete general-source DCP v2 Lemma 2.3 folded-switch proof and Lemma 2.4 proof were directly read in the current batch, at the versioned source https://arxiv.org/html/2404.05700v2, §2.2, (2.6)--(2.14). The finite switching normalization was directly read in ADC v4 §§3.1--3.2 through (3.14), https://arxiv.org/html/1912.07973v4. The native local-IIC prerequisite and actual-history conditioning are proved in the unchanged RD/NH chain, whose independent interaction review was also read in full at SHA256 2c89ad5088e98a45e386920e727e34298fdfba1949204303a97105fd1ee67e60.

No mathematical executable, current-count cutoff, source simulation or numerical critical estimate was used. The reviewer changed only this new scratch review and its own source ledger. Source hashing is metadata, separate from the analytic proof.
