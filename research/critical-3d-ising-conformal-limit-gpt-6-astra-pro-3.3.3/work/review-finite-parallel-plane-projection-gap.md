# Independent review of the finite parallel-plane projection gap

Batch 92 adoption copy of the complete independent FPG review, with UPF's later completed review bound separately from FPG's original freeze. [Exact originals, roles and source scopes](../input/plane-families-source-audit.md).

Unit Ising 3.3.3. Reviewer: review_native_initial_cost. **PASS: all FPG1–FPG14 and the unnumbered arguments are valid at their stated scope; no mandatory revision.** This is the new FPG nonauthor review, not a second UPF or ancestor review vote.

The objects reviewed in full are author main 1060ef23c1daafd058470fa8a9186d31478e9c15 (11,513 B / 166 LF; SHA-256 275017fbcba03d635e49bf5a059410e6c085af12d38e4f9831f164786f4d93fa) and metadata dc5544cd9891e54f72870323474d8af0ca92ff19 (8,110 B / 129 LF; SHA-256 4dc1acfecdb2d31d86b144d40c3723e81adafcafb676ecbc002a9dc6e70b8dbc). They were freshly fetched and independently checked as complete exact UTF-8 strings. Both remain unchanged.

Root and retained_profile_continuation are the two authors: root proposed the annihilator/compact-parameter dual certificate and one-plane recovered-side route; the continuation author supplied the joint-trace, adjoint, collision and constant details and wrote the proof. I supplied no FPG proof input before its freeze and first received its mathematical text after freezing. My immediately preceding UPF independent review is a previously completed prerequisite check, not authorship of this new proof. Neither FPG author is an independent reviewer.

The FPG freeze at 2026-10-08 21:38:03 UTC correctly records that UPF was then still awaiting final independent review. My UPF review was subsequently frozen at 21:40:47 UTC and completely read back at 21:41:00 UTC. Its two actual blobs are b205befa1e36d3968a3b9d7fe9d8364ee081e267 and 6116686ab33790cd939fee84c3cd1592793f9ffa; I have fetched both again and verified complete equality. This later binding supplies the prerequisite's completed-review status without rewriting the historical FPG text or claiming repository adoption.

## 1. Covariance, source and observation family: FPG1–FPG5

The family remains the actual continuum covariance kernels from NKO's prescribed SQ subsequences in the original critical free nearest-neighbor Ising model. The source is the original full Gaussian \(w(t,x)=e^{-(t^2+|x|^2)/2}\). The test-profile adjective Gaussian does not assert that the original Ising field limit is Gaussian.

PFI/NKO provide the exact Bochner convention, variance \(v=\int W^2F=\int wb\), common \(v_-\le v\le v_+\), common physical envelope, and \(w\le b\le1\). UPF1–UPF11 provide one \(d,c,L>0\) such that each kernel has a possibly moving normal/tangential box \(I\times U\), centered within the \(L\)-ball, with \(F\ge c\). The same original plane orientation is used. This is precisely the uniform-box input just independently reviewed; it is stronger than PFI's old kernel-dependent positive box.

The auxiliary centered Gaussian realization is a realization of this covariance Hilbert space. All subsequent quantities can equally be defined in that Hilbert space, so no original-field Gaussianity, current-law replacement or additional defect-collapse hypothesis is needed. The parameter set is exactly each fixed integer \(M\ge1\), each fixed finite \(A\ge0\), and all deterministic \(\mathbf s\in[-A,A]^M\). The target is normalized by the unchanged \(v\). Repeated planes are explicitly allowed.

The closed real linear span in FPG4 contains every Schwartz test on each listed plane. This is a complete continuum linear trace observation space. It is not the original lattice hard-plane sigma-algebra, and the proof never identifies the two.

## 2. Genuine joint traces and Fourier signs: FPG6–FPG7

PFI6–PFI8 first justify the actual normal trace: \(m(p)=\int F(q,p)\,dq\) is locally integrable, finite almost everywhere and has polynomial ball-mass growth. In particular \(\int m|\widehat f|^2<\infty\) for every Schwartz \(f\). This is an inherited proved property; a formal restriction of an arbitrary tempered distribution would not suffice.

With the plus-sign Fourier transform declared in FPG6, the translate of the normal mollifier has coefficient \(e^{iqs}\widehat\eta(\varepsilon q)\widehat f(p)\). Nonnegative unit-mass \(\eta\) gives \(|\widehat\eta|\le1\), and \(\widehat\eta(\varepsilon q)\to1\). The squared spectral difference from \(e^{iqs}\widehat f\) is bounded by \(4F|\widehat f|^2\), whose integral is finite by the preceding fiber estimate. Dominated convergence therefore proves convergence in the actual covariance norm, not only weak distributional convergence.

For any finite number of planes, the sum of the convergent vectors converges. In physical coordinates the limiting covariance is \(\kappa(s_i-s_j,x-y)\). Uniformly in the normal displacement, the inherited envelope is bounded by an integrable tangential singularity \(C\max(1,|x-y|^{-3/2})\). The convolution of the absolute Schwartz tests decays rapidly. Thus the physical dominated-convergence argument also works for coincident planes and for the diagonal tangential set, without a contact term.

With this convention, the covariance inner product is the integral of the first coefficient times the complex conjugate of the second against \(F\). The Gaussian bulk coefficient is the real even function \(W\). Hence FPG7 has exactly the stated phase \(e^{iqs_j}\) and squared modulus. No extra \(2\pi\) factor appears under the declared Bochner convention. The norm is finite by the just proved trace integrability and the finite bulk variance.

Any finite real linear combination of trace tests can be grouped into one real Schwartz \(f_j\) on each labelled plane. Allowing arbitrary complex coefficients on a fixed spectral fiber only enlarges the approximation class. A lower bound established for that enlarged class therefore applies to the original real span, with no measurable minimizer or fiber-inverse formula required.

## 3. The formal adjoint and exact annihilation: FPG8–FPG9

For inner product linear in the first argument, a direct integration by parts against a compactly supported test gives
\[
 \langle(D-is)u,v\rangle
 =\int u\,\overline{(-D+is)v}
 =\langle u,(-D+is)v\rangle .
\]
Thus the stated formal adjoint has the correct sign. The formal adjoint of the product reverses factor order, but the constant-coefficient factors commute, so it is exactly \(\prod_j(-D+is_j)\). All derivatives of \(\chi_{q_0}G_{\mathbf s}\) remain compactly supported inside \(I\). No boundary contribution survives.

For \(u=\sum_jz_je^{iqs_j}\), each exponential is killed by its own factor \(D-is_j\); commutation permits that factor to be applied first. Additional identical factors do not invalidate the conclusion. This proof includes every repeated-position pattern. It does not require linear independence of the exponentials.

Since \(P_{\mathbf s}(g-u)=G_{\mathbf s}\) and the bump is real, FPG9 is the exact positive identity
\[
 N=\int\chi_{q_0}|G_{\mathbf s}|^2
   =\langle g-u,P_{\mathbf s}^*(\chi_{q_0}G_{\mathbf s})\rangle_I .
\]
Although a pure exponential need not be square integrable on the entire real line, this use of the formal adjoint is legitimate: the dual test is compactly supported, integration by parts is local, and the final Cauchy–Schwarz estimate is on the finite interval \(I\). No global \(L^2\) membership for \(u\) is silently assumed.

## 4. Compactness without a separation assumption: FPG10–FPG11

Applying \(D-is\) to \(gQ\) gives \(g(Q'-qQ-isQ)\). Starting with \(Q=1\), this produces a degree-\(M\) polynomial with leading coefficient \((-1)^M\), for every parameter vector. The leading coefficient is independent of the positions and cannot cancel when they coincide. Since \(g>0\), the resulting \(G_{\mathbf s}\) cannot vanish on an open interval.

The fixed bump is nonnegative and positive on an open interval. Therefore \(N(\mathbf s,q_0)>0\) for every \((\mathbf s,q_0)\), including \(A=0\) and all coincident positions. Its coefficients are continuous in \(\mathbf s\), and translating the bump is continuous in \(q_0\). For \(|q_0|\le L\), all supports lie in the fixed bounded interval \([-L-d,L+d]\). On this interval all the finitely many polynomial coefficients, Gaussian derivatives and bump derivatives needed for the order-\(M\) adjoint vary continuously and are uniformly bounded on \([-A,A]^M\times[-L,L]\).

These facts prove continuity of \(N\) and of the squared dual \(L^2\) norm, not merely pointwise finiteness. Compactness consequently gives a strictly positive minimum \(n_{M,A}\) and a finite maximum \(B_{M,A}\). Moreover the dual cannot vanish at any parameter because its pairing with \(g\) equals \(N>0\); in particular \(B_{M,A}>0\).

Cauchy–Schwarz in the exact identity now yields
\[
 \|g-u\|_{L^2(I)}^2
 \ge\frac{N(\mathbf s,q_0)^2}{\|\psi_{\mathbf s,q_0}\|_2^2}
 \ge\frac{n_{M,A}^2}{B_{M,A}}>0
\]
for every complex coefficient vector. Taking the infimum proves FPG11. No inverse Gram matrix, uniform minimum plane separation, or continuity of the optimal span under coalescence is used. The number depends on \(M,A\) and the fixed box/bump constants; no uniformity as \(M\) or \(A\) grows is proved.

## 5. From finite combinations to the complete record: FPG12

For every \(p\in U\), the unchanged bulk coefficient is \(W(q,p)=a_pg(q)\), where \(a_p=(2\pi)^{3/2}e^{-|p|^2/2}\). Since the box center lies in the \(L\)-ball, \(|p|\le L+\sqrt2d\), giving the stated common positive \(a_*\). Dividing the finite coefficients by \(a_p\) is always legitimate.

Restricting the nonnegative integral in FPG7 to \(I\times U\), using \(F\ge c\), and applying FPG11 pointwise in \(p\) gives \(c|U|a_*^2\zeta_{M,A}\). No restriction on the \(p\)-dependence of the coefficients is needed: the inequality holds for every coefficient vector at every such fiber. All integrals are nonnegative and measurable; the original finite combination has finite covariance norm.

The lower bound is independent of the finite Schwartz combination \(Y\). The distance to the closed span is the infimum of exactly these distances, or follows by norm convergence of an approximating sequence \(Y_n\). Thus the same bound survives the full Hilbert closure. Dividing by \(v\le v_+\) yields FPG12 with the correct inequality direction. This is an elementary Hilbert-space closure after the continuum covariance has already been fixed, not a lattice/continuum or infinite-observation-strength interchange.

## 6. One-plane recovered energy: FPG13–FPG14

The common physical envelope gives a uniform Schur bound for \(T=\sqrt a\,\kappa_P\,\sqrt a\): integrate the two-dimensional \(|u|^{-3/2}\) singularity near zero and use the Gaussian square root outside. This is the same unnormalized plane operator as in NKO/UPF. Translation invariance makes its same-plane covariance independent of which position \(s_j\) is selected.

Because \(M\ge1\), one listed plane is available. The chosen test \(a^2\) is real Schwartz. Its covariance with the original bulk target is
\[
 \int a(x)^2b(s,x)\,dx
 \ge e^{-A^2/2}\int a^3
 =e^{-A^2/2}\frac{2\pi}{3}.
\]
The first inequality uses exactly \(b(s,x)\ge w(s,x)=e^{-s^2/2}a(x)\). Its variance is
\(\langle a^{3/2},Ta^{3/2}\rangle\le\Theta\int a^3\),
because multiplying \(a^{3/2}\) by \(\sqrt a\) gives the test \(a^2\). These powers and the integral \(2\pi/3\) are correct.

The positive covariance ensures the test has positive variance by covariance Cauchy–Schwarz. Projection onto this single variable is contained in the entire trace span. Its explained fraction is therefore a valid lower bound for \(1-r_{\mathbf s}\). Squaring the covariance bound and dividing by \(v\,\operatorname{Var}(Z)\) gives exactly \(e^{-A^2}(2\pi/3)/(v_+\Theta)\). Taking the stated minimum with the loss constant and \(1/4\) proves both inequalities in FPG5.

## 7. Scope, source depth and determination

The theorem is uniform over the actual SQ kernel family and all deterministic positions in a fixed compact box for a fixed finite number of parallel planes. It includes repeated and approaching positions. It is not uniform for infinitely many planes, increasing \(M\), unbounded \(A\), or changing orientations. The proof neither has nor needs a random-current law or \(\delta_R\to0\) premise. It does not identify a joint occupation atom, substitute continuum traces for microscopic hard records, or provide a native floor or a non-Gaussian scaling-limit theorem.

UPF's author and review objects were actually rebound at their frozen identities. I reuse my completed full UPF proof review and its exact source scopes, freshly checking UPF LF1–121 for the current dependency. PFI and NKO were previously completely read; this task freshly read PFI LF1–101 and NKO LF1–167. PFIR was freshly checked at LF77–109; my retained previous PFIR scope is LF77–141 only, not the authors' own full-reading claim. The companion ledger records these distinctions explicitly. No new external primary reading or exhaustive novelty search is claimed; the new annihilator and Hilbert-space arguments above are self-contained.

All numbered and unnumbered FPG proof steps have been reconstructed. There are no mandatory corrections. This is one new complete independent FPG review; no ancestor receives an additional review vote. Only exact-byte metadata calculations were executed, with my own previously authored helper. No author helper, shell, filesystem, mathematical checker, enumeration, simulation or numerical approximation was used. The two author objects and all older freezes are unchanged; only the two authorized new review orphan blobs are written.
