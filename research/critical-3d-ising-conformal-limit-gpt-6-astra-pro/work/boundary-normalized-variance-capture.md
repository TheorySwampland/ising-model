# Boundary-normalized capture of the original source variance

Research date: 2026-10-06. Read live main: `3ff012341dcc16345825235b4449ae0ccec8cc69`. Original obligations investigated: O2 and O3. Only the existing pro unit is writable. The predecessor and all earlier mathematical bodies remain unchanged. No original CFT obligation is completed.

The preceding fragment transport theorem assumes that the observed colored-FK fragments capture almost all of the original source variance. Its available boundary estimate carries an l1-source/standard-deviation factor which can grow. This note removes that factor: a small ORIGINAL-temperature plus-boundary source mean, divided by the original free standard deviation, suffices with an explicit modulus of order b sqrt(log(1/b)). It does not prove that this boundary ratio is small on fixed-dilation critical buffers. The color-selective comparison and positive-source GHS mechanism are inherited finite inputs, reconstructed below; no literature-priority claim is made.

## 1. Setting and statement

Let H=(V,E) be any finite zero-field free Ising graph with finite nonnegative couplings K_e. Hidden vertices and parallel interactions are allowed. Let B subset V contain the support of a nonzero nonnegative source w. Put

\[
 M=\sum_i w_i\sigma_i,\qquad v=E_H M^2>0,\qquad
 m_B=\langle M\rangle_{B,K}^{+},\qquad b=m_B/\sqrt v.                 \tag{1}
\]

The plus boundary in (1) fixes ALL vertices of V minus B to plus, retaining the original couplings on internal edges. Equivalently its field at i in B is h_i=sum_(j outside B) K_ij. Edges joining exterior vertices cancel from this marginal. If B=V the boundary field is zero and m_B=0. Neither a doubled-temperature boundary magnetization nor a conditional variance replaces (1).

Draw two independent original replicas and their colored-FK geometry, as in `fk-fragment-variance-brackets.md`. Conditional on their overlap eta, the two induced color domains have free FK-Ising laws at doubled couplings. Use only the colored bonds whose TWO endpoints lie in B. Their components are certified fragments, with source masses a_D. Define

\[
 Q_B=\sum_{D\text{ fragment}}a_D^2,\qquad
 \varepsilon_B=1-E_H Q_B/v.                                      \tag{2}
\]

The physical defect is delta=(3v^2-E_H M^4)/(2v^2). All expectations in (2) use the actual H geometry, not the geometry of a new free model on B. The full colored connectivity is G_H(i,j), not G_H(i,j)^2. Repeated source indices are retained, and have no omitted diagonal contribution because B contains the source support.

**Theorem 1.** For every such H,B,w, 0<=epsilon_B<=1. For every u>=b,

\[
 \boxed{\varepsilon_B\le\min\{1,\ 2[b(b+u)+e^{-u^2}]\}.}          \tag{3}
\]

If b=0 then epsilon_B=0. In particular define Phi(0)=0, Phi(b)=1 for b>1, and for 0<b<=1 put

\[
 u_b=\sqrt{1+\log(1/b)},\qquad
 \boxed{\Phi(b)=\min\{1,\ 2b[b+u_b+e^{-1}]\}.}                  \tag{4}
\]

Then epsilon_B<=Phi(b)=O(b sqrt(log(1/b))) as b decreases to zero. The constants are independent of graph volume, source support, source weights, and the exterior geometry. This is a sufficient quantitative capture condition, not a universal bound on b itself and not an assertion that small b is necessary.

There is also a completely finite sufficient input: v_0=<M^2>_B^f<=v by ordinary spin GKS, hence b<=b_local:=m_B/sqrt(v_0). In (3) one can replace b by this larger number and take u>=b_local. Equivalently Phi(b_local) is a valid bound, since Phi is nondecreasing (on 0<b<=1, the derivative of b sqrt(1+log(1/b)) is positive). This does NOT assert that the captured colored variance itself is at least v_0; that different comparison remains unproved.

## 2. The boundary variable and a positive-field moment estimate

For A subset B let R_B(A) be the mean of M_A=sum_(i in A) w_i sigma_i in the doubled-coupling Ising model on A with boundary fields 2h_i, i in A. Edges from A into B minus A are ABSENT, not boundary fields. Edges from A to V minus B generate 2h_i, even if a particular original overlap configuration has inactive exterior vertices. Thus R_B is a local maximal boundary response. It is nonnegative and increasing in A by GKS.

Let nu_B^{++} be the overlap law of TWO independent original-temperature Ising systems on B with the plus boundary from (1). Set Z=R_B(A)/sqrt(v) when A is drawn from this law. Then

\[
 \boxed{Z\ge0,\quad E_{++}Z=b,\quad
 E_{++}e^{tZ}\le\exp(tb+t^2/4)\quad(t\ge0).}                     \tag{5}
\]

Here and below ++ refers to a NEW reference pair with plus boundary; it is not a conditioning of the original free pair on a particular long history.

To prove (5), condition that pair on its overlap. The plus rotation X_+=(M+M')/2 is on A with doubled bonds and fields 2h. The minus rotation lives on its complement with doubled bonds and ZERO field. Consequently R_B(A)=E_{++}[X_+|eta_B] and E R_B=m_B. For the original plus Ising source, GHS at nonnegative fields gives

\[
 {d^2\over ds^2}\log\langle e^{sM}\rangle_B^+
 =\operatorname{Var}_{h+sw}(M)\le v_0:=\langle M^2\rangle_B^f\le v.
\]

Only entrywise covariance decrease under nonnegative field is used, contracted with w_i w_j>=0; no arbitrary signed Loewner order is asserted. Integrate twice, apply the result to two independent sources divided by two, and use conditional Jensen to get (5). More precisely t^2/4 can be replaced by t^2 v_0/(4v).

The color-selective comparison in `overlap-buffer-saturation.md`, Sections 2--3, yields, for every increasing function F of A,

\[
 E_H F(S_+\cap B)\le E_{++}F(A).                                \tag{6}
\]

For clarity, this is the finite mechanism. The overlap weight Z_(L+)(S) Z_(L-)(V minus S) satisfies the FKG lattice condition by nonnegative vertex-insertion expansions and GKS. First fix exterior overlaps to plus using increasing overlap fields. Then strengthen ONLY plus-domain couplings along an auxiliary exterior spanning tree, sending them to infinity. Each likelihood ratio is increasing in S: when both endpoints are present it is cosh(ell)[1+tanh(ell) G_S(a,b)], otherwise one. Thus the overlap set increases stochastically. Conditional on the resulting common exterior spin sign, the two original interior replicas have independent equal-sign boundary laws. Their overlap law is nu_B^{++}, irrespective of that common sign. This proves (6), including powers of R_B. If the exterior is empty, R_B=0 and the needed moment conclusions are immediate. Simultaneous strengthening of both color couplings is NOT asserted to order the overlap set.

## 3. Squared boundary response controls missed quadratic mass

At a fixed full overlap let S_+=S and S_-=V minus S. Write f_H(S) for the free doubled-domain source second moment on S and f_B(A) for its restriction to A=S intersect B. GKS gives f_H(S)>=f_B(A).

Pin the active exterior S minus B to a common plus spin by positive ghost couplings. GKS increases the EVEN source second moment. Its induced fields in A are at most 2h, so a further nonnegative-field increase gives

\[
 f_H(S)\le\langle M_A^2\rangle_{A,2K,2h}
 \le f_B(A)+R_B(A)^2.                                          \tag{7}
\]

The last inequality is GHS covariance decrease at nonnegative fields, plus the square of the mean. It is not obtained by stochastically ordering two spin-flip-symmetric spin laws. The opposite color obeys the same bound using B minus A.

Conditional on eta, the full FREE FK law in each color, restricted to its bonds inside B, stochastically dominates the free FK law on that induced subdomain. This is the ordinary q=2 domain/ boundary-wiring comparison applied at fixed eta, not an ordering of the ANNEALED colored bond law. Therefore

\[
 E[Q_B\mid\eta]\ge f_B(S\cap B)+f_B(B\setminus S).
\]

Use E[f_H(S)+f_H(V minus S)]=v, (7), color symmetry of the original free pair, and (6) to obtain the main finite budget

\[
 \boxed{0\le v-E Q_B\le2E_{++}R_B^2.}                           \tag{8}
\]

No factor ||w||_1 appears in (8). This is the additional step needed to use boundary moments for the GEOMETRIC variance-capture budget, rather than only for coordinate-posterior convergence.

For reference let M'=sum_i w_i tau_i, X_+=(M+M')/2, X_-=(M-M')/2, and define the existing coordinate certificate c_B=1-4E[E(X_+^2|eta_B)E(X_-^2|eta_B)]/v^2. Put d_+=f_H(S)-f_B(A), d_-=f_H(V minus S)-f_B(B minus A). Its exact remainder is

\[
 \delta-c_B={4\over v^2}\{E[E(d_+|\eta_B)E(d_-|\eta_B)]-E[d_+d_-]\}.
\]

Cross terms involving the eta_B-measurable f_B cancel. Its known nonnegative sign uses conditional overlap FKG. Discard the final nonnegative product and use Cauchy--Schwarz, conditional Jensen, color symmetry, (7), and (6):

\[
 \boxed{0\le\delta-c_B\le\min\{1,4E_{++}Z^4\}.}                 \tag{9}
\]

The boundary-moment mechanism is also present in the earlier archived localization calculation; it is reconstructed here and not claimed new. The new capture application (8) and the mean-sensitive tail estimates below avoid importing that note's stronger random-domain uniqueness assertion, which is not needed.

## 4. A mean-sensitive one-sided Gaussian tail calculation

This section is elementary probability. For ANY nonnegative Z satisfying (5), Chernoff gives P(Z>b+r)<=exp(-r^2), r>=0. For u>=b, let T=b+u. Pointwise Z^2<=T Z+Z(Z-T)_+. Tail integration gives

\[
 E Z^2\le Tb+\int_u^\infty(b+2r-u)e^{-r^2}\,dr
 \le b(b+u)+e^{-u^2}.                                         \tag{10}
\]

The last discarded term is (b-u) times a nonnegative integral. Equations (8),(10) prove (3). For 0<b<=1 choose u=u_b>=1>=b; then exp(-u_b^2)=b/e, proving (4). If b=0, nonnegative Z of zero mean vanishes. No division by a rare overlap probability occurs.

There is a useful direct certificate rate. For u>=max{b,1}, write Z^4<=T^3 Z+(Z^4-T^3Z)1_(Z>T). On the tail, b+r<=2r, so

\[
 E Z^4\le b(b+u)^3+32\int_u^\infty r^3e^{-r^2}\,dr
 =b(b+u)^3+16(u^2+1)e^{-u^2}.                                 \tag{11}
\]

Combining (9),(11), for 0<b<=1,

\[
 \boxed{\delta-c_B\le\min\{1,
 4b[(b+u_b)^3+(16/e)(u_b^2+1)]\}
 =O\big(b[1+\log(1/b)]^{3/2}\big).}                            \tag{12}
\]

The orders and constants are upper estimates; no optimality among physical Ising systems is claimed. A second/fourth boundary moment computed exactly may be preferable to (10)--(12).

## 5. Actual critical-state consequences and the remaining scale question

At the specified nearest-neighbor critical free state on Z^3, fix finite B containing a finite positive source. Apply the finite inequalities in larger free boxes. Once they include B and all its neighbors, the boundary fields and reference ++ pair on B are fixed. All source moments, coordinate certificates and internal-bond fragment observables depend on finitely many spins and auxiliary edge uniforms, so their expectations pass to the free-state limit. Hence (3)--(12) hold at EVERY such finite critical experiment, with v the ORIGINAL infinite-state variance and m_B the original-temperature finite plus mean.

The preceding `fragment-field-transport.md` gives one coupling of recolored fragments to the original field: for |h_i|<=w_i, normalized mean-square error is at most epsilon_B. It also gives all fixed mixed moments and a compact H^(-s) bound for s>3/2. Those conclusions now follow with epsilon_B replaced by Phi(b). For any growing sources and finite buffers,

\[
 \boxed{b_N={\langle M_{w_N}\rangle_{B_N,\beta_c}^+
                 \over\sqrt{\langle M_{w_N}^2\rangle_{\beta_c}^f}}
 \longrightarrow0
 \quad\Longrightarrow\quad \varepsilon_{B_N,w_N}\longrightarrow0.} \tag{13}
\]

More explicitly, the squared scalar W2 error and local mean-square H^(-s) error are O(b_N sqrt(1+log(1/b_N))). For each fixed even degree 2k>=4, the normalized mixed-moment error is O_k(b_N[1+log(1/b_N)]^(k-1/2)), by the previously proved modulus and its elementary monotonicity near zero. The direct coordinate-certificate remainder is (12). None of these conclusions requires unique Gibbs states on random doubled domains; the pinned selected-free coloring theorem is sufficient for the reconstructed infinite field.

For fixed source, ADS critical continuity implies m_B->0 on box exhaustions, hence recovers fixed-source capture with a source-normalized error. For growing sources it gives no uniform rate. In particular (13) is NOT proved for B_N equal to a fixed multiple of the source scale. The positive-critical-defect requirement remains separate: small approximation error alone cannot make c_(B_N), U_(B_N), or delta_N bounded below by a positive constant.

There is a simpler and STRONGER comparison for the free-buffer SPIN LAW. Pinning the original exterior plus increases even moments by GKS, and GHS bounds its covariance by the zero-field free-buffer covariance. Therefore

\[
 \boxed{0\le v-v_0\le m_B^2,\qquad (v-v_0)/v\le b^2.}       \tag{14}
\]

The inherited positive-source FK deletion coupling (`source-martingale-deletion-coupling.md`, Sections 1--3) consequently gives normalized mean-square error at most b^2 between the original source and a fresh FREE-BUFFER Ising source, simultaneously for probes dominated by w. Ordinary FK's internal bond restriction also dominates free FK on B, so its own missed variance is at most b^2. These conclusions are standard GKS/GHS combined with the already existing coupling; this note does not claim them as a new universal field-transport mechanism.

They do not resolve the COLORED internal-fragment budget. In particular E Q_B>=v_0 for the colored geometry is neither proved nor disproved here. The previous negative overlap Fourier coefficients still exclude a naive coefficientwise GKS proof. The useful new content of (8)--(13) is an exterior-uniform quantitative guarantee for those colored fragments and their geometric defect observables, rather than a claim to improve the simpler free-buffer spin-law transport.

## 6. Exact controls and evidence

The boundary condition is sufficient, not necessary: for a single source spin with an exterior neighbor of tangent 1/2, the internal singleton captures all its variance (epsilon=0), although b=1/2.

A family distinguishes the new budget from the old l1 bound. Take n=m^4 disjoint three-vertex paths, put source weight one on their two endpoints, let B contain all endpoints but none of their middle vertices, and give both edges tangent t=m^(-3), m>=2. Direct spin sums give

\[
 v=2n(1+t^2),\quad m_B=2nt,\quad
 b^2={2m^4\over m^6+1}\longrightarrow0,\quad
 \varepsilon_B={1\over m^6+1}.
\]

The preceding bound 2||w||_1 m_B/v equals 4m/(1+m^(-6)) and is vacuous after clipping. The new bound tends to zero. This is a calibration family on disconnected finite graphs, not the critical lattice or a continuum test-shape result. No positive limiting defect is inferred.

The checker independently constructs original Gibbs weights, plus-boundary Gibbs weights and colored-FK geometry. It checks conditional fragment capture, squared wired-domain losses, monotonicity in active sets, boundary moment domination through degree six, and certificate remainders. Selected models also use independent replica/Bernoulli enumeration. Gaussian-tail consequences are checked against rational upper envelopes of their analytic bounds, not certified by floating integrals. General all-field GHS, tail integration and infinite-volume passage are proved/cited in the text and are not replaced by finite tests.

Sources: Ding--Song--Sun, arXiv:2107.09243v3, Corollary 1.3 / Remark 1.4 for the classical nonnegative-field GHS special case; Aizenman--Duminil-Copin--Sidoravicius, arXiv:1311.1937v3 for critical zero magnetization; van Engelenburg--Heeney--Lis, arXiv:2609.01362v1, Sections 3.2--3.4 for the finite colored representation and attribution. Internal input: `overlap-buffer-saturation.md`, Sections 2--3, rederived in (6); `fk-fragment-variance-brackets.md`; `fragment-field-transport.md`. No disputed CJN coupling monotonicity is used.

Decision: the remaining scale input can now be stated solely in terms of the standard original-temperature boundary/source ratio (13), without an extra l1 factor. The active question remains a native growing-source boundary estimate together with an independent positive defect mechanism. This batch supplies neither. Do not replace those two estimates by more recoloring variants or existence-only buffers. The genuinely different challenger remains a direct native two-sourced-current meeting estimate. All O1--O5 stay open.
