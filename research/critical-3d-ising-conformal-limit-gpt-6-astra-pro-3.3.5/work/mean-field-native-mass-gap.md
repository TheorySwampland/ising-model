# A mean-field native mass and information gap

2026-10-08 UTC. Ising 3.3.5, batch 18. Author: root. This is a finite pair-ferromagnetic Ising benchmark with the original ordered-source current law, not an assertion about the nearest-neighbour critical model on Z3. It tests a proposed positive-witness step left after [NPG](native-process-globalization.md): can positive native mass, a connected source path, a spectral component-mass law, or eventual microscopic information by themselves force a positive macroscopic native posterior process?

An explicit family below has native and complete masses converging in W3 to the same mean-one exponential law, a Gaussian normalized magnetization, and a vanishing complete native posterior process on the whole time half-axis. Its source-direction covariance-difference integral also vanishes. The graph family has growing degree and couplings tending to zero; none of the original cubic spatial SQ estimates is asserted for it. A positive result specific to the original Z3 geometry is not ruled out.

The earlier published [3.3.4 SR27--SR31](https://github.com/TheorySwampland/ising-model/blob/48a729d15f7fff5f7a7746963349c7dfac334e9e/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.4/work/shared-root-source-splitting-batch17.md) already give a connected fixed-coupling path family with positive original native mass and vanishing defect/CP mean. That simpler mass-versus-defect obstruction is not claimed here as new. The present benchmark simultaneously realizes the exact source spectral exponential reference in W3, growing native mass before normalization, whole-time full-posterior collapse, and the unweighted source-direction integral. Root read SR in full after deriving and writing the initial benchmark, before publication; this attribution is part of the frozen result.

## 1. Model, exact laws, and statement

Let H_n be the complete simple graph on n vertices, n at least 2. Choose
\[
 0<\varepsilon_n<1,\qquad
 t_n=\frac{1-\varepsilon_n}{n},\qquad K_n=\operatorname{arctanh}t_n,
 \qquad b_n=nt_n=1-\varepsilon_n .
 \tag{MF1}
\]
All physical edges have finite positive coupling K_n. Spins have the zero-field free Ising law. Throughout the proof n is finite before any limit. Write
\[
 X_n=\sum_{i=1}^n\sigma_i,\quad
 V_n=EX_n^2=n\chi_n,\quad F_i=E(X_n\sigma_i)=\chi_n,\quad
 q_i=\chi_n^{-1},\quad \widehat X_n=X_n/\sqrt{V_n}.
 \tag{MF2}
\]
The equality for F_i follows from permutation symmetry, not an infinite-volume approximation. All weights w_i equal one. The covariance matrix G has row sum chi_n. Consequently A=G/chi_n is a positive contraction with constant eigenvector of eigenvalue one; the source spectral probability used in SL/MS is exactly a unit atom at one. Its exponential-mixture mass reference is exactly Exp(1) for every n.

Sample ordered physical marks (a,b) with probability G_ab/V_n, then a current with boundary a triangle b. Keep a=b: its parity boundary is empty but its physical root is a. Let S be the complete component of a in the odd-edge graph of this current, including an isolated marked root. Its full independent metadata is U. When a second independent original vacuum current is added to this same source current, let C be the full positive-union component of a. This defines the original pair-plus-vacuum law Q_n, and S is a subset of C in this explicit geometric coupling.

This coupling is used only for the two mass variables in this manuscript. In the NPG comparison experiment an independently drawn comparison component and the native geometry must still be drawn with their stated independence; no independent hit identity is applied to the coupled S and C here.

After sampling U, draw fresh original spins and independent Brownian noises, and observe
\[
 Y_i(t)=\sqrt{q_i}\sigma_i t+B_i(t),\qquad
 \mathcal G_t=\sigma(Y_i(s):s\le t,\ 1\le i\le n),\qquad
 \mathcal K_t=\mathcal G_t\vee\sigma(U,\sigma_S).
 \tag{MF3}
\]
All Gaussian coordinates, including those in S, remain present. Let
\[
 M_n^{\rm odd}=|S|/\chi_n,\quad M_n^{\rm cmp}=|C|/\chi_n,\quad
 \delta_n=-\kappa_4(X_n)/(2V_n^2).
\]
For the mass and Gaussian assertions assume epsilon_n tends to zero and n epsilon_n squared tends to infinity. For the process assertion impose the stronger n epsilon_n cubed tends to infinity. The concrete choice epsilon_n=n^{-1/4} satisfies both. Then
\[
 \begin{gathered}
 \varepsilon_n\chi_n\longrightarrow1,\qquad
 \widehat X_n\Longrightarrow N(0,1)\quad\hbox{with every fixed moment},\qquad
 \delta_n\longrightarrow0,\\
 W_3(\mathcal L(M_n^{\rm odd}),\mathrm{Exp}(1))\longrightarrow0,\qquad
 W_3(\mathcal L_{Q_n}(M_n^{\rm cmp}),\mathrm{Exp}(1))\longrightarrow0,\\
 P(C=S)\longrightarrow1 .
 \end{gathered}
 \tag{MF4}
\]
For every n the full scalar posterior has the quantitative bound
\[
 \boxed{\quad
 E\sup_{t\ge0}W_1\!\left(
 \mathcal L(\widehat X_n\mid\mathcal K_t),
 \mathcal L(\widehat X_n\mid\mathcal G_t)\right)^2
 \le \kappa_n:=\frac{8}{n\varepsilon_n^3}.
 \quad}
 \tag{MF5}
\]
In particular the normalized native mean process has the same upper bound. Every target F with coordinate oscillations at most 2L_F/sqrt(V_n) has
\[
 E\sup_{t\ge0}|E(F\mid\mathcal K_t)-E(F\mid\mathcal G_t)|^2
 \le L_F^2\kappa_n.
 \tag{MF6}
\]
This includes any L_F-Lipschitz function of the normalized uniform magnetization. Finally, for F=widehat X_n, put
\[
 a_i(t)=\operatorname{Cov}(F,\sigma_i\mid\mathcal K_t),\qquad
 c_i(t)=\operatorname{Cov}(F,\sigma_i\mid\mathcal G_t).
\]
The source-direction integral satisfies
\[
 \boxed{\quad
 \int_0^\infty E\sum_iq_i[a_i(t)-c_i(t)]^2\,dt
 \le\kappa_n+6\sqrt{\kappa_n}\longrightarrow0.
 \quad}
 \tag{MF7}
\]

## 2. Even graphs and an exact source-path sublaw

In this section abbreviate epsilon_n, t_n, b_n to epsilon, t, b. Let
\[
 \Xi_m(t)=\sum_{\substack{\omega\subset E(H_m)\\\partial\omega=\varnothing}}
                 t^{|\omega|},\qquad \Xi_0(t)=\Xi_1(t)=1.
\]
Whenever m is smaller than n the edge parameter remains t_n; it is not reset to t_m. Summing the multiplicities of a current at fixed parity gives a product of cosh(K_n) and this even-graph weight. Thus the original vacuum odd graph has law t^{|omega|}/Xi_n.

An even graph in which v is not isolated contains a simple cycle through v. For a fixed length-l simple cycle gamma, removing its edges leaves an even graph, and positivity of the even partition function gives
\[
 P(\gamma\subset\omega)
 =t^l\Xi_{E(H_n)\setminus E(\gamma)}/\Xi_n\le t^l .
\]
There are (n-1)_{l-1}/2 unoriented simple cycles of length l through v. Hence
\[
 P(v\hbox{ is not isolated in }\omega)
 \le u_n:=\frac{b^3}{2n\varepsilon},\qquad
 1-|D|u_n\le\frac{\Xi_{n-|D|}(t)}{\Xi_n(t)}\le1.
 \tag{MF8}
\]
The second ratio is exactly the probability that no odd edge is incident to the prescribed vertex set D. A negative displayed lower bound is harmless; the probability is always nonnegative.

For k=0,...,n-1, the probability that the native component is a single simple path of length k, with its ordered marks at its ends, is exactly
\[
 p_n(k)=
 \frac{(n)_{k+1}t^k\Xi_{n-k-1}(t)}
             {n\chi_n\Xi_n(t)}
 =\frac{b^k}{\chi_n}\,A_n(k)R_n(k+1),
 \quad
 A_n(k)=\prod_{j=1}^k(1-j/n),\quad
 R_n(k+1)=\frac{\Xi_{n-k-1}}{\Xi_n}.
 \tag{MF9}
\]
Indeed its path edges are fixed, all other odd edges incident to that path are absent, and the remainder is an arbitrary even graph on the remaining vertices. There are (n)_{k+1} ordered simple paths. At k=0 the marks coincide and the native component is an isolated marked root. These diagonal channels are included both in the numerator and in V_n; they are not subtracted after normalization.

For comparison the elementary high-temperature path union bound gives
\[
 \chi_n\le\sum_{k=0}^{n-1}b^k A_n(k)\le\varepsilon^{-1}.
 \tag{MF10}
\]
To prove the first inequality, every odd graph with two distinct sources contains a simple path between them; removing that path leaves an even graph on the graph with those path edges removed. Sum over all such paths and bound its even partition by Xi_n. Multiple possible paths only overcount. The a=b terms give the k=0 contribution one.

Set
\[
 h_n=b^n+\frac{b+b^3/2}{n\varepsilon^2}.
\]
The product bound A_n(k)>=1-k(k+1)/(2n), MF8, and
\(\varepsilon\sum_{k\ge0}b^k k(k+1)=2b/\varepsilon^2\) yield
\[
 1-h_n\le\varepsilon\chi_n\le1,\qquad
 P(S\hbox{ is a single path with its marks at the ends})\ge1-h_n.
 \tag{MF11}
\]
Here the missing geometric tail k>=n contributes b^n. Explicitly, multiply the sublaw sum in MF9 by epsilon chi_n and use
1-A_n(k)R_n(k+1)<=k(k+1)/(2n)+(k+1)u_n.
The finite sums are bounded by their infinite geometric counterparts. The sum of the sublaw is at most one; the upper bound epsilon chi_n<=1 then gives both claims.

There is also a total-variation estimate for the unscaled cardinality. If K has probability epsilon b^k on k>=0, then
\[
 \|\mathcal L(|S|)-\mathcal L(K+1)\|_{\rm TV}\le h_n .
 \tag{MF12}
\]
For k<n, the native cardinality probability is at least p_n(k)>=epsilon b^k A_n(k)R_n(k+1). Sum the positive deficits against the geometric probability, including its k>=n tail. For two probability measures that sum of deficits equals total variation. Thus epsilon|S| converges weakly to Exp(1), and MF11 changes epsilon to 1/chi_n. This is not total-variation convergence to a continuous exponential law.

## 3. The complete component and its moments

The original first- and second-occupation identities [DE6](deletion-energy-response.md) apply on every finite ferromagnetic graph. For the uniform row profile in MF2 they read
\[
 E_{Q_n}M_n^{\rm cmp}=1,\qquad
 E_{Q_n}[(M_n^{\rm cmp})^2+\Gamma_C]=2,\qquad
 E_{Q_n}(M_n^{\rm cmp})^3\le10,
 \quad
 \Gamma_C=\chi_n^{-2}\sum_{i,j}(G_{ij}-G^{H_n\setminus C}_{ij})^2.
 \tag{MF13}
\]
Deleted covariances are extended by zero at removed vertices. These identities use the original ordered-source law, including repeated physical marks. In the explicit coupling S subset C they imply \(E|S|\le\chi_n\) and \(E|S|^2\le2\chi_n^2\).

Conditional on an edge having even current parity, it has a positive even multiplicity with probability
\[
 p_{\rm ev}=1-\operatorname{sech}K_n
           =1-\sqrt{1-t_n^2}\le t_n^2 .
\]
These multiplicities are independent over edges and independent of the parity graph, once the parity is fixed. The second vacuum parity graph is independent of S. If that parity graph has no odd edge incident to S and neither current adds a positive even edge incident to S, then C=S. Union bounds, MF8, and E|S|<=chi_n give
\[
 P(C\ne S)
 \le (u_n+2n p_{\rm ev})\,E|S|
 \le\frac{b_n^3}{2n\varepsilon_n^2}
       +\frac{2b_n^2}{n\varepsilon_n}.
 \tag{MF14}
\]
It is immaterial that this counts edges with both endpoints in S: it only enlarges the exceptional event. No spatial percolation comparison is used.

MF12 and MF14 imply that both normalized mass laws converge weakly to Exp(1). MF13 supplies second-moment uniform integrability, so both second moments converge to 2 and E Gamma_C tends to zero. To obtain W3, a bounded third moment alone would not suffice. Section 4 pays the missing third-moment comparison.

## 4. Gaussian magnetization and the third-moment payment

This subsection gives a self-contained mean-field limit; it is not inferred from delta_n tending to zero. The Hubbard Gaussian identity writes the actual spin law as a mixture of independent spins with mean tanh s, where the mixing density is proportional to
\[
 \exp\!\left[-\frac{s^2}{2K_n}+n\log\cosh s\right].
 \tag{MF15}
\]
Put z=s sqrt(n epsilon_n). Since
\[
 \frac{K_n^{-1}-n}{n\varepsilon_n}\longrightarrow1,\qquad
 n\{\log\cosh(z/\sqrt{n\varepsilon_n})
          -z^2/(2n\varepsilon_n)\}\longrightarrow0
\]
at every fixed z when n epsilon_n squared tends to infinity, this mixing variable converges to a standard Gaussian with every fixed moment. For domination use log cosh s<=s squared/2 and, for all large n, (K_n^{-1}-n)/(n epsilon_n)>=1/2. The normalizing integrals converge to sqrt(2 pi), so Gaussian domination controls every polynomial moment.

Conditionally on s, the normalized mean is
sqrt(n epsilon_n) tanh(z/sqrt(n epsilon_n)), which tends to z and is bounded in absolute value by |z|. The centered sum of the conditionally independent bounded spins has pth moment at most C_p n^{p/2} for every fixed p>=2, uniformly in s. After division by (n/epsilon_n)^{p/2} this tends to zero. The corresponding lower moments follow by Holder. Therefore X_n/sqrt(n/epsilon_n) tends to a standard Gaussian with every fixed moment. MF11 then gives the first line of MF4 and delta_n tends to zero.

Here is a finite, coincidence-sensitive estimate for the squared fourth-cumulant energy. Write g_n=G_ij=(chi_n-1)/(n-1) for i different from j and
\[
 U(i,j,k)=-\kappa_4(X_n,\sigma_i,\sigma_j,\sigma_k),\qquad
 J_{3,n}=\frac{1}{6n\chi_n^4}\sum_{i,j,k}U(i,j,k)^2.
\]
By spin squaring and permutation symmetry, U(i,i,i)=2chi_n, U(i,i,k)=2chi_n g_n for i different from k, and U has a single nonnegative value u_dist on all ordered distinct triples. Nonnegativity is the zero-field Lebowitz sign, including its exact repeated-label versions. Summing U gives -kappa_4(X_n)=2delta_n n^2chi_n^2. For n>=3,
\[
 \begin{split}
 J_{3,n}
 &=\frac{2}{3\chi_n^2}
      +\frac{2(n-1)g_n^2}{\chi_n^2}
      +\frac{(n-1)(n-2)u_{\rm dist}^2}{6\chi_n^4}\\
 &\le
 \frac{2}{3\chi_n^2}+\frac{2}{n-1}
 +\frac{2\delta_n^2n^2}{3(n-1)(n-2)}
 \longrightarrow0 .
 \end{split}
 \tag{MF16}
\]
All three coincidence sectors are retained. The n=2 case is irrelevant to the limit and uses only the first two sectors.

For this constant source vector the positive-profile chain in [DE5](deletion-energy-response.md) equals one after normalization. Thus its exact third-visit identity is
\[
 E_{Q_n}[(M_n^{\rm cmp})^3+3M_n^{\rm cmp}\Gamma_C+6T_C]
       =6+6J_{3,n},\qquad T_C\ge0.
 \tag{MF17}
\]
Weak convergence to Exp(1) gives liminf E(M_cmp)^3>=6. Dropping the nonnegative two deletion terms and using MF16 gives the reverse limsup. Hence the third moments converge to 6; E(M_cmp Gamma_C) and E T_C tend to zero. For the odd mass, domination by M_cmp and its weak Exp(1) limit similarly force its third moment to 6. Weak convergence plus convergence of the third absolute moment gives both W3 assertions in MF4. This step, not merely the bound of 10 in MF13, supplies third-moment uniform integrability.

The exact finite Laplace identity [SL3](spectral-component-mass-law.md) now has reference 1/(1+t):
\[
 0\le \frac1{1+t}-E_{Q_n}e^{-tM_n^{\rm cmp}}
   =\frac{\mathcal A_n(t)}{V_n}
       +E_{Q_n}[e^{-tM_n^{\rm cmp}}(\Xi_C(t)-1)] .
 \tag{MF18}
\]
Both nonnegative costs tend uniformly to zero on the whole deterministic half-axis: on 0<=t<=T use the W1 distance times T; on t>=T use 1/(1+T). This is an additional consistency check for the actual finite Ising output, with pure-noise signal on deleted sites. It does not assert the cubic spatial SQ inputs or unweighted all-strength likelihood smallness.

## 5. Uniform pin influence, for every observation time

We prove the finite influence estimate used here instead of applying a zero-field estimate to random posterior fields. In a pair Ising model an edge with coupling K has one-site heat-bath total-variation influence at most tanh K, uniformly in all external fields. This follows by maximizing one half of the difference of the two tanh conditional means as the other local field varies; its maximum is tanh K.

For any fixed real field h and any two prescribed configurations on a k-site set S, couple their conditional Gibbs laws by the same heat-bath updates, with the extremal all-plus and all-minus S boundaries as upper and lower bounds. In their stationary finite monotone coupling, let d_i be the probability that the extremal spins disagree. Put d_i=1 on S. The update influence gives, for i outside S,
d_i<=sum_{j not i} t_n d_j. Summing and enlarging the right side to every i gives
\[
 \sum_i d_i\le k+(n-1)t_n\sum_i d_i,\qquad
 \sum_i d_i\le\frac{k}{1-(n-1)t_n}\le\frac{k}{\varepsilon_n}.
 \tag{MF19}
\]
Finite positive-temperature heat-bath chains have the stated unique invariant Gibbs laws. Their common-noise monotone coupling supplies the stationary comparison. The same extremal coupling bounds any two boundary configurations, even when those configurations themselves are not ordered.

If F has coordinate oscillations at most 2L_F/sqrt(V_n), this coupling proves
\[
 |\mu_h(F\mid\sigma_S=s)-\mu_h(F\mid\sigma_S=s')|
 \le\frac{2L_F k}{\varepsilon_n\sqrt{V_n}} .
 \tag{MF20}
\]
Averaging the second boundary over its actual marginal under mu_h gives the same comparison with mu_h(F). For F=widehat X_n the pushforward coupling also gives the W1 bound between the two full scalar conditional laws, with L_F=1. Mixtures of those couplings give the comparison to the unpinned scalar law.

The actual Gaussian posterior at time t is exactly mu_h(t), with h_i(t)=sqrt(q_i)Y_i(t); the factor exp[-t sum q_i/2] is spin independent. The hard posterior is its genuine conditional law on S. MF19--20 are uniform in all real h, so they hold simultaneously for all t along the continuous observation paths. They do not result from interchanging a limit with a time supremum. Conditional on U, S is independent of the fresh spins and noises. Consequently MF13 gives
\[
 E\sup_{t\ge0}W_1(\nu^+_{n,t},\nu_{n,t})^2
 \le\frac{4E|S|^2}{\varepsilon_n^2V_n}
 \le\frac{8\chi_n}{n\varepsilon_n^2}
 \le\frac8{n\varepsilon_n^3}.
 \tag{MF21}
\]
The same proof with L_F yields MF6. Thus the positive order-one native q-mass from MF4 coexists with a vanishing full-time, complete macroscopic posterior comparison. No changed current law, erased Gaussian coordinate, or data-dependent source selection is involved.

## 6. The source-direction integral and microscopic entropy

For F=widehat X_n put J(t)=E|E(F|K_t)-E(F|G_t)| squared. The finite two-filtration identity used in FNC/NPG is
\[
 J'(t)=E\sum_iq_i(a_i-c_i)^2-2E[Z_F(t)\beta_F(t)],
 \qquad 0\le E[Z_F\beta_F]\le J(t).
\]
Its hypotheses hold: b_i=1, F_i^X=chi_n, and q_i F_i^X=1. The smaller-filtration posterior carries its genuine drift in the larger filtration; it is not treated as a martingale there. By MF5, J(t)<=kappa_n, whence
\[
 \int_0^T E\sum_iq_i(a_i-c_i)^2dt
 \le \kappa_n(1+2T).
 \tag{MF22}
\]
The unbiased estimate sum_i Y_i(T)/(sqrt(q_i)T sqrt(V_n)) has noise variance
n chi_n/(T V_n)=1/T. Its mean-square error bounds mmse(F|G_T), and more conditioning only reduces its average. Since every q_i is positive, both observation filtrations recover all finite spins as t tends to infinity. Apply each posterior martingale's own Ito isometry, then (a-c) squared<=2a squared+2c squared:
\[
 \int_T^\infty E\sum_iq_i(a_i-c_i)^2dt\le4/T .
 \tag{MF23}
\]
Choosing T=kappa_n^{-1/2} proves MF7. There is no exponential time weight.

For comparison, the native record retains substantial microscopic entropy. Every original single-spin conditional field has magnitude at most (n-1)K_n<1. The last strict inequality follows from K_n<atanh(1/n) and log(1+x)<x. Therefore, with
c_*=h_2((1+tanh 1)/2)>0 in nats, the entropy chain rule and conditioning on all the other spins give
\[
 c_* E|S|\le H(\sigma_S\mid U)\le(\log2)E|S|,
 \qquad E|S|/\chi_n\longrightarrow1.
 \tag{MF24}
\]
Thus this entropy diverges when epsilon_n tends to zero, whereas MF5 and MF7 vanish under n epsilon_n cubed tending to infinity. The separate trajectory-information manuscript identifies the microscopic trace integral that pays this entropy. MF24 alone already shows why eventual recovery of many bits is not a lower bound for the normalized source-direction process.

## 7. Scope, source, and calibration

The original finite current definitions, first/second occupation identities and third-visit identity are adopted from DE Sections 1--5, including the NW ancestry explicitly recorded there. Those finite DE definitions, proofs and profile bounds were read for this use; a new complete reading of every ancestor is not claimed. The source spectral reference and exact damped likelihood identity are adopted from SL, with MS's earlier publication attribution preserved there. FNC/NPG supply the finite two-filtration identity and its sign estimate; Section 5 gives a separate direct uniform-field pin argument for the new finite process bound.

The even-cycle estimate, exact source-path sublaw, its total-variation geometric approximation, the complete-component comparison, the coincidence-sector J3 bound, and their combination into this benchmark were derived in this batch. Gaussian Curie-Weiss limits and heat-bath influence methods themselves are not claimed as new general methods. No global literature-priority assertion is made.

The accompanying [exact checker](../check/mean-field-native-mass-gap.py) reconstructs finite Gibbs weights, high-temperature source parity graphs and complete-component weights separately. It includes diagonal source marks, checks MF9--13, the three cumulant coincidence sectors and MF17, and, on small complete graphs, separately enumerates the five edge classes of the actual two-current positive union. Root ran the saved script once through uv run --no-project python; its complete stdout is the [result](../check/mean-field-native-mass-gap.json). All six fixtures passed, including 140 original spin atoms, 33,930 parity-graph candidates, and 31,375 separate five-class candidates. These are candidate enumeration counts, not all admissible source records. It uses standard-library rational arithmetic; no floating-point Gaussian quadrature or simulation proves the limits. The nonauthor proof review is separate from this author execution.

This family is deliberately explicit about the boundary of its conclusion: uniform positive sources on growing complete graphs are not the original Gaussian spatial source on the fixed-degree nearest-neighbour critical cubic lattice. The original positive-witness problem still needs a genuinely spatial native estimate or another original-model mechanism. Positive complete or native mass, connectedness, a correct W3 spectral mass law, Gaussian-branch algebra, and positive microscopic entropy are insufficient by themselves.
